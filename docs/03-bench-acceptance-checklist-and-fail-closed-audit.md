# Bench Acceptance Checklist & Fail-Closed Offline Audit

**Direct answer:** this verified bench acceptance workflow directly blocks pre-filled `true` signoffs by starting from [`configs/r1_7a_handeye_acceptance_template.json`](../configs/r1_7a_handeye_acceptance_template.json), where every field begins as `"PENDING"`, enforcing `scripts/verify_r1_7a_serial_and_urdf.sh` under `set -euo pipefail`, and requiring exit code `0` from [`scripts/audit_handeye_calibration.py`](../scripts/audit_handeye_calibration.py). Backed by 8 passing unit tests, the fail-closed auditor rejects any `"PENDING"` value, missing field, >0.50 px reprojection error, >20 ms camera-joint skew, URDF SHA256 mismatch, or single-frame joint-state spike.

![Official Unitree R1-7a robotic arm](https://www.lllrobots.com/assets/unitree_official/r1-7a/card.jpg)

![Official Unitree Z1 robotic arm](https://www.lllrobots.com/assets/unitree_official/z1/card.jpg)

![Official Unitree Dex3-1 force-controlled hand](https://www.lllrobots.com/assets/unitree_official/dex3-1/card.png)

## 1. Fail-Closed Acceptance Criteria Table

| Acceptance Field | Required Value to Pass | Why Fail-Closed Matters |
| --- | --- | --- |
| `acceptance_status` | `"OBSERVED_SIGNED"` (rejects `"PENDING"`) | Prevents blank template files from passing CI or procurement signoff |
| `calibration_mode` | `"unicalib_v0_2_1_custom_dataset"` or `"verified_live_adapter"` | Enforces honest `UniCalib v0.2.1` mode tracking for standalone `R1-7a` |
| `focus_check_passed` & `auto_accept_verdict` | Both boolean `true` | Blocks blurry optics or rejected extrinsic solves before data collection |
| `reprojection_error_px` | Numeric `> 0.0` and `<= 0.50` | Catches millimeter mount drift before collecting unusable episodes |
| `max_cam_joint_skew_ms` | Numeric `>= 0.0` and `<= 20.0` | Prevents silent `80–200 ms` image-to-joint misalignment (`xr_teleoperate#337`) |
| `urdf_sha256 == expected_urdf_sha256` | Exact 64-hex SHA256 match | Blocks mismatched left-arm or legacy URDF files (`r1-7a_sdk`) |
| `episode_fsync_verified` & `trajectory_spikes` | `true` and `0` spikes exceeding `max_joint_step_rad` | Prevents swallowed write errors (`#339`) and Dex3-1/Dex5-1 spike overloads (`#108`) |

## 2. Running the Strict Serial/URDF Check & Fail-Closed Auditor

```bash
# 1. Verify serial group, CPU arch, /dev/ttyUSB*, and exact URDF SHA256 (fails immediately on error)
bash scripts/verify_r1_7a_serial_and_urdf.sh /path/to/r1-7a_sdk /path/to/approved_r1_7a_urdf.sha256

# 2. Confirm the unedited PENDING template FAILS CLOSED (expected exit code = 1)
python3 scripts/audit_handeye_calibration.py --record configs/r1_7a_handeye_acceptance_template.json

# 3. Run the 8 fail-closed unit tests locally
python3 -m unittest discover -s scripts -p "test_*.py" -v
```

## 3. Interpreting Fail-Closed Rejections & Bench Remediation

- **Rejected on `PENDING` or missing key**: Copy `configs/r1_7a_handeye_acceptance_template.json` to a dated bench receipt file and populate observed serial number, firmware version, `r1-7a_sdk` commit hash, and operator signoff before re-running.

- **Rejected on `URDF SHA256 mismatch`**: Pull the approved `unitreerobotics/r1-7a_sdk` revision, confirm the exact URDF path loaded by your kinematics solver, and re-run `sha256sum -c` rather than overriding the expected digest.

- **Rejected on `reprojection_error_px > 0.50` or `max_cam_joint_skew_ms > 20.0`**: Re-tighten camera mounts, lock manual focus rings, verify `teleimager v2.1.2` stream timestamps, and re-solve extrinsics in `UniCalib v0.2.1` custom dataset mode.

- **Rejected on single-frame joint spike (`> 0.35 rad`)**: Inspect raw serial/episode logs for dropped frames or uninitialized buffers before replaying trajectories onto [Unitree Dex3-1](https://www.lllrobots.com/en/products/dex3-1.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) or [Unitree Dex5-1](https://www.lllrobots.com/en/products/dex5-1.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) hands.

## 4. Platform & Delivery Boundaries

- **Physical bench safety**: Always verify your approved bench emergency stop, workspace perimeter, and low-speed initial checkout before running closed-loop trajectories.
- **Full-stack GUMA ecosystem**: See [unitree-dev-onboarding-notes](https://github.com/zbrteamo/unitree-dev-onboarding-notes), [unitree-g1-ros2-isaaclab-quickstart](https://github.com/zbrteamo/unitree-g1-ros2-isaaclab-quickstart), and [unitree-go2-edu-ros2-starter](https://github.com/zbrteamo/unitree-go2-edu-ros2-starter) for **GUMA Robots Studio**, **GUMA Motion Studio**, and **GUMA Embodied Brain** humanoid and quadruped onboarding checklists.

---

**Ready to schedule R1-7a hardware procurement or live bench verification?**
[Unitree R1-7a Product Page](https://www.lllrobots.com/en/products/r1-7a.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) ·
[Full R1-7a Buying Guide](https://www.lllrobots.com/en/insights/unitree-r1-7a-arm-sdk2-buying-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) ·
[Request Engineering Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration&source=r1-7a) ·
[GUMA Robotics Shanghai Showroom](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration)
