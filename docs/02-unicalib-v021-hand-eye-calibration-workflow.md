# UniCalib v0.2.1 Hand-Eye Calibration Workflow for Unitree R1-7a

**Direct answer:** `unitreerobotics/uni_calib` (`UniCalib v0.2.1`) directly provides browser-based focus sharpness checks, `eye-to-hand` extrinsic solving, and automatic Accept/Reject verdicts, while its official live hardware list names `R1-A7-D`. For a standalone **Unitree R1-7a**, run `UniCalib v0.2.1` in **custom dataset mode** (feeding synchronized camera frames, verified end-effector poses from pinned URDF kinematics, and camera intrinsics), keep camera-to-joint skew `<= 20 ms` with `teleimager v2.1.2`, and gate every session offline via [`scripts/audit_handeye_calibration.py`](../scripts/audit_handeye_calibration.py) before recording datasets.

![Official Unitree R1-7a seven-axis robotic arm](https://www.lllrobots.com/assets/unitree_official/r1-7a/card.jpg)

![Official Unitree Dex3-1 force-controlled three-finger hand](https://www.lllrobots.com/assets/unitree_official/dex3-1/card.png)

![Official Unitree Dex5-1 five-finger bionic hand](https://www.lllrobots.com/assets/unitree_official/dex5-1/card.png)

## 1. Upstream Manipulation Pipeline Failure Modes & Controls

| Pipeline Stage | Reported Community Failure Mode | Deterministic Control in This Repo | Honest Scope Note |
| --- | --- | --- | --- |
| **Optics & Extrinsic Calibration** | Lens defocus or millimeter mount drift after repeated arm stops (`uni_calib v0.2.1`) | Require `focus_check_passed: true`, `auto_accept_verdict: true`, and `reprojection_error_px <= 0.50` | Standalone `R1-7a` uses `UniCalib v0.2.1` custom dataset mode unless a live adapter is bench-verified |
| **Multi-Camera Synchronization** | 80–200 ms skew across head stereo and wrist RGB-D streams (`xr_teleoperate#337` + `teleimager v2.1.2`) | Require `max_cam_joint_skew_ms <= 20.0` and monotonic timestamps | Verify actual `teleimager` `DepthPacket` zstandard bandwidth under full bench frame rate |
| **Episode Writer & Spike Hygiene** | Silent disk write exceptions (`xr_teleoperate#339`) and single-frame state spikes (`unitree_lerobot#108`) | Fail-closed audit checks `episode_fsync_verified: true` and rejects NaN/inf or delta-jump spikes | Protects Dex3-1 / Dex5-1 finger actuators during offline replay |
| **URDF & Kinematics Pinning** | Outdated left-arm URDF causing systematic end-effector offset (`r1-7a_sdk` commits + `xr_teleoperate#340`) | `scripts/verify_r1_7a_serial_and_urdf.sh` (`set -euo pipefail`) enforces `sha256sum -c` against approved checksums | Never hash `README.md`; hash the exact URDF loaded by your kinematics solver |

## 2. Custom Dataset Mode Workflow for Standalone Unitree R1-7a

1. **Pin SDK & URDF first**: Run `bash scripts/verify_r1_7a_serial_and_urdf.sh` against your approved `r1-7a_sdk` commit and URDF `.sha256` file before moving the arm.

2. **Collect synchronized calibration pairs**: Capture 15–30 diverse, vibration-settled arm poses in front of your external (`eye-to-hand`) or wrist camera, recording synchronized RGB images, verified camera intrinsics, and base-to-flange SE(3) transforms computed from the pinned URDF.

3. **Solve & score in `UniCalib v0.2.1` custom dataset mode**: Verify focus sharpness passes, review the automatic Accept/Reject verdict, and record the measured `reprojection_error_px` into your bench acceptance JSON (replacing `PENDING`).

4. **Run the fail-closed offline auditor**: Execute `python3 scripts/audit_handeye_calibration.py --record your_bench_record.json` and confirm exit code `0` before launching multi-hour data collection.

---

## 3. Engineering Desk & Related Guides

Comparing bimanual R1-7a / G1-D calibration workflows with **GUMA Robots Studio**, **GUMA Motion Studio**, and **GUMA Embodied Brain**?

- [Unitree R1-7a Product Page](https://www.lllrobots.com/en/products/r1-7a.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration)
- [Full R1-7a Buying Guide](https://www.lllrobots.com/en/insights/unitree-r1-7a-arm-sdk2-buying-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration)
- [UniCalib & Teleimager Technical Guide](https://www.lllrobots.com/en/insights/unitree-unicalib-r1-7a-teleimager-hand-eye-calibration-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration)
- [Request Calibration Coaching](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration&source=r1-7a)
