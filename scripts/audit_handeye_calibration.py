#!/usr/bin/env python3
"""audit_handeye_calibration.py

Zero-dependency, strictly FAIL-CLOSED offline quality auditor for Unitree R1-7a
hand-eye calibration records (UniCalib v0.2.1 custom dataset mode) and sample joint frames.

Rejects:
- Missing required fields or any 'PENDING' value
- Invalid calibration_mode
- focus_check_passed != True or auto_accept_verdict != True
- reprojection_error_px <= 0 or > max_reproj_px (default 0.50)
- max_cam_joint_skew_ms < 0 or > max_skew_ms (default 20.0)
- Invalid/mismatched 64-hex urdf_sha256 vs expected_urdf_sha256
- episode_fsync_verified != True
- Empty/non-monotonic/NaN/inf/wrong-DoF/single-frame-spike joint frames (#108 / #339)
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path
from typing import Any

HEX64_RE = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)
ALLOWED_MODES = {"unicalib_v0_2_1_custom_dataset", "verified_live_adapter"}
REQUIRED_KEYS = (
    "acceptance_status",
    "robot_model",
    "serial_number",
    "firmware_version",
    "r1_7a_sdk_commit",
    "calibration_mode",
    "focus_check_passed",
    "auto_accept_verdict",
    "reprojection_error_px",
    "max_cam_joint_skew_ms",
    "urdf_sha256",
    "expected_urdf_sha256",
    "episode_fsync_verified",
    "operator_signoff",
    "sample_joint_frames",
)


def _is_real_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val)


def audit_record(
    rec: dict[str, Any],
    *,
    expected_dof: int = 7,
    max_reproj_px: float = 0.50,
    max_skew_ms: float = 20.0,
    max_joint_step_rad: float = 0.35,
) -> tuple[bool, list[str]]:
    errors: list[str] = []
    if not isinstance(rec, dict):
        return (False, ["Record root must be a JSON object"])

    for key in REQUIRED_KEYS:
        if key not in rec:
            errors.append(f"Missing required field: '{key}'")
        elif isinstance(rec[key], str) and rec[key].strip().upper() == "PENDING":
            errors.append(f"Field '{key}' is still PENDING (fail-closed until bench-observed)")
        elif rec[key] is None or (isinstance(rec[key], str) and not rec[key].strip()):
            errors.append(f"Field '{key}' is empty/null")

    if rec.get("acceptance_status") != "OBSERVED_SIGNED":
        errors.append(
            f"acceptance_status={rec.get('acceptance_status')!r} must be 'OBSERVED_SIGNED'"
        )

    mode = rec.get("calibration_mode")
    if mode not in ALLOWED_MODES:
        errors.append(f"calibration_mode={mode!r} not in allowed modes {sorted(ALLOWED_MODES)}")

    for bkey in ("focus_check_passed", "auto_accept_verdict", "episode_fsync_verified"):
        if rec.get(bkey) is not True:
            errors.append(f"{bkey} must be boolean true (got {rec.get(bkey)!r})")

    reproj = rec.get("reprojection_error_px")
    if not _is_real_number(reproj) or reproj <= 0.0 or reproj > max_reproj_px:
        errors.append(
            f"reprojection_error_px={reproj!r} must be finite in (0, {max_reproj_px}]"
        )

    skew = rec.get("max_cam_joint_skew_ms")
    if not _is_real_number(skew) or skew < 0.0 or skew > max_skew_ms:
        errors.append(
            f"max_cam_joint_skew_ms={skew!r} must be finite in [0, {max_skew_ms}]"
        )

    u_got = rec.get("urdf_sha256")
    u_exp = rec.get("expected_urdf_sha256")
    if not isinstance(u_got, str) or not HEX64_RE.match(u_got):
        errors.append("urdf_sha256 must be a valid 64-character hex SHA256 digest")
    if not isinstance(u_exp, str) or not HEX64_RE.match(u_exp):
        errors.append("expected_urdf_sha256 must be a valid 64-character hex SHA256 digest")
    if isinstance(u_got, str) and isinstance(u_exp, str) and u_got.lower() != u_exp.lower():
        errors.append(f"URDF SHA256 mismatch: got {u_got[:12]} != expected {u_exp[:12]}")

    frames = rec.get("sample_joint_frames")
    if not isinstance(frames, list) or len(frames) < 2:
        errors.append("sample_joint_frames must contain at least 2 observed frames for continuity check")
    else:
        prev_ts: float | None = None
        prev_q: list[float] | None = None
        for idx, fr in enumerate(frames):
            if not isinstance(fr, dict):
                errors.append(f"frame[{idx}] is not an object")
                continue
            ts = fr.get("ts_ms")
            q = fr.get("q_rad")
            if not _is_real_number(ts):
                errors.append(f"frame[{idx}] missing valid numeric ts_ms (#339)")
                continue
            if prev_ts is not None and ts <= prev_ts:
                errors.append(f"frame[{idx}] non-monotonic timestamp {ts} <= {prev_ts}")
            if not isinstance(q, list) or len(q) != expected_dof or not all(_is_real_number(x) for x in q):
                errors.append(
                    f"frame[{idx}] q_rad must be {expected_dof} finite floats (got {type(q).__name__} len={len(q) if isinstance(q, list) else 'n/a'})"
                )
                continue
            if prev_q is not None:
                max_delta = max(abs(a - b) for a, b in zip(q, prev_q))
                if max_delta > max_joint_step_rad:
                    errors.append(
                        f"frame[{idx}] single-frame joint spike {max_delta:.3f} rad > {max_joint_step_rad} rad (#108)"
                    )
            prev_ts = float(ts)
            prev_q = [float(x) for x in q]

    return (len(errors) == 0, errors)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fail-closed Unitree R1-7a hand-eye calibration auditor.")
    parser.add_argument("--record", type=Path, required=True, help="Path to bench acceptance JSON record")
    parser.add_argument("--expected-dof", type=int, default=7, help="Expected arm DoF (default: 7 for R1-7a)")
    parser.add_argument("--max-reproj-px", type=float, default=0.50, help="Max reprojection error in pixels")
    parser.add_argument("--max-skew-ms", type=float, default=20.0, help="Max camera-to-joint skew in ms")
    parser.add_argument("--max-joint-step-rad", type=float, default=0.35, help="Max allowed single-frame joint jump")
    args = parser.parse_args()

    try:
        rec = json.loads(args.record.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"record": str(args.record), "passed": False, "errors": [f"JSON load error: {exc}"]}, indent=2))
        return 1

    ok, errs = audit_record(
        rec,
        expected_dof=args.expected_dof,
        max_reproj_px=args.max_reproj_px,
        max_skew_ms=args.max_skew_ms,
        max_joint_step_rad=args.max_joint_step_rad,
    )
    print(json.dumps({"record": str(args.record), "passed": ok, "error_count": len(errs), "errors": errs}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
