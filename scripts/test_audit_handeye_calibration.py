#!/usr/bin/env python3
"""Unit tests verifying strictly fail-closed behavior of audit_handeye_calibration.py."""

from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

import audit_handeye_calibration as aud

CONFIGS_DIR = Path(__file__).resolve().parents[1] / "configs"


class TestAuditHandEyeCalibration(unittest.TestCase):
    def setUp(self) -> None:
        self.valid_rec = json.loads(
            (CONFIGS_DIR / "r1_7a_handeye_sample_pass.json").read_text(encoding="utf-8")
        )
        self.pending_rec = json.loads(
            (CONFIGS_DIR / "r1_7a_handeye_acceptance_template.json").read_text(encoding="utf-8")
        )

    def test_synthetic_valid_fixture_passes(self) -> None:
        ok, errs = aud.audit_record(self.valid_rec)
        self.assertTrue(ok, errs)

    def test_pending_template_fails_closed(self) -> None:
        ok, errs = aud.audit_record(self.pending_rec)
        self.assertFalse(ok)
        self.assertTrue(any("PENDING" in e for e in errs))

    def test_missing_required_fields_fails_closed(self) -> None:
        ok, errs = aud.audit_record({"unrelated": True})
        self.assertFalse(ok)
        self.assertGreaterEqual(len(errs), 5)

    def test_reprojection_error_above_threshold_rejected(self) -> None:
        bad = copy.deepcopy(self.valid_rec)
        bad["reprojection_error_px"] = 0.65
        ok, errs = aud.audit_record(bad)
        self.assertFalse(ok)
        self.assertTrue(any("reprojection_error_px" in e for e in errs))

    def test_camera_joint_skew_above_20ms_rejected(self) -> None:
        bad = copy.deepcopy(self.valid_rec)
        bad["max_cam_joint_skew_ms"] = 24.5
        ok, errs = aud.audit_record(bad)
        self.assertFalse(ok)
        self.assertTrue(any("max_cam_joint_skew_ms" in e for e in errs))

    def test_urdf_sha256_mismatch_rejected(self) -> None:
        bad = copy.deepcopy(self.valid_rec)
        bad["urdf_sha256"] = "b" * 64
        ok, errs = aud.audit_record(bad)
        self.assertFalse(ok)
        self.assertTrue(any("URDF SHA256 mismatch" in e for e in errs))

    def test_single_frame_state_spike_rejected(self) -> None:
        bad = copy.deepcopy(self.valid_rec)
        bad["sample_joint_frames"][1]["q_rad"][2] = 1.45
        ok, errs = aud.audit_record(bad)
        self.assertFalse(ok)
        self.assertTrue(any("spike" in e for e in errs))

    def test_wrong_dof_6_joint_frame_rejected_for_7_dof_r1_7a(self) -> None:
        bad = copy.deepcopy(self.valid_rec)
        bad["sample_joint_frames"][0]["q_rad"] = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]
        ok, errs = aud.audit_record(bad, expected_dof=7)
        self.assertFalse(ok)
        self.assertTrue(any("7 finite floats" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
