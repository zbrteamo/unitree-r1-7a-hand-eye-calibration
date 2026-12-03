# Unitree R1-7a SDK Integration & Hand-Eye Calibration

This repository provides a strict, fail-closed **Unitree R1-7a SDK integration** and **Unitree R1-7a hand-eye calibration** toolkit for 2026 manipulation laboratories. Maintained by **GUMA Robotics (Shanghai)**—builders of **GUMA Robots Studio**, **GUMA Motion Studio**, and **GUMA Embodied Brain**—it directly separates Unitree's standalone `unitreerobotics/r1-7a_sdk` (Ubuntu 20.04+ C++ serial transport) from humanoid `unitree_sdk2`, aligns `UniCalib v0.2.1` custom dataset boundaries, and includes 3 engineering guides plus a fail-closed offline calibration auditor (verified with 8 unit tests) that catches 100% of missing fields, `PENDING` records, focus failures, reprojection drift (>0.50 px), camera-joint skew (>20 ms), URDF mismatches, and single-frame state spikes.

![Official Unitree R1-7a seven-axis robotic arm](https://www.lllrobots.com/assets/unitree_official/r1-7a/card.jpg)

![Official Unitree Dex3-1 force-controlled three-finger dexterous hand](https://www.lllrobots.com/assets/unitree_official/dex3-1/card.png)

![Official Unitree Dex5-1 five-finger bionic dexterous hand](https://www.lllrobots.com/assets/unitree_official/dex5-1/card.png)


<!-- TOP_SANDBOX_3D_CTA:START -->
## Interactive 3D Sandbox & 1080P Real-Robot Demos

- **Zero-Login 25,645-Point Real-Robot 3D Virtual Sandbox**: [Launch GUMA Robots Studio 3D Sandbox](https://www.lllrobots.com/studio-demo/?lang=en&utm_source=github&utm_medium=readme_top&utm_campaign=unitree-r1-7a-hand-eye-calibration) — test multi-robot LiDAR point-cloud scenes, navigation paths, and fleet workflows directly in your browser with zero account signup.

- **1080P Real-Robot Autonomous Footage**: [Watch GUMA Robots Studio 1080P Demos](https://www.lllrobots.com/en/studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-r1-7a-hand-eye-calibration) — real-hardware showroom navigation, autonomous box-carrying workflows, and deployment architecture.

- **1080P Performance & Motion Console**: [Explore GUMA Motion Studio 1080P Demos](https://www.lllrobots.com/en/motion-studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-r1-7a-hand-eye-calibration) — 7-mode motion playback and live choreography control for complete Unitree humanoid platforms.
<!-- TOP_SANDBOX_3D_CTA:END -->

## 1. Visual Hardware Matrix & Global Coaching Flow

![Unitree Robotic Arms Matrix (R1-7a, Z1, D2 & Dexterous Hands)](assets/diagram_03_unitree_arms_matrix.webp)

![Unitree Dex3-1 & Dex5-1 Dexterous Hands and LeRobot Integration Matrix](assets/diagram_05_dex_hands_lerobot_matrix.webp)

![GUMA Robotics Global Hardware & 1-on-1 Coaching Flow](assets/diagram_02_guma_global_coaching_flow.webp)

## 2. Guides, Acceptance Templates & Fail-Closed Scripts

| Resource | What It Covers | Path |
| --- | --- | --- |
| **R1-7a SDK Integration & Arm Selection (vs. Z1 / D2)** | Standalone `r1-7a_sdk` (Ubuntu 20.04+ Serial) vs. humanoid `unitree_sdk2`, ROS 2 adapter scoping, and arm/hand payload budgets | [docs/01-r1-7a-sdk-integration-and-arm-selection.md](docs/01-r1-7a-sdk-integration-and-arm-selection.md) |
| **UniCalib v0.2.1 Hand-Eye Calibration Workflow** | Official live list (`R1-A7-D`) vs. standalone `R1-7a` custom dataset mode, `teleimager v2.1.2` sync, and `#337/#339/#108` hygiene | [docs/02-unicalib-v021-hand-eye-calibration-workflow.md](docs/02-unicalib-v021-hand-eye-calibration-workflow.md) |
| **Bench Acceptance Checklist & Fail-Closed Audit** | Replacing `PENDING` fields with observed serial/firmware/URDF hashes before training or physical replay | [docs/03-bench-acceptance-checklist-and-fail-closed-audit.md](docs/03-bench-acceptance-checklist-and-fail-closed-audit.md) |
| **Bench Acceptance Template (`PENDING`)** | Starts in fail-closed `PENDING` state until observed bench telemetry and URDF SHA256 are recorded | [configs/r1_7a_handeye_acceptance_template.json](configs/r1_7a_handeye_acceptance_template.json) |
| **Sanitized Synthetic Passing Fixture** | Synthetic CI fixture (`synthetic_fixture: true`) demonstrating a complete passing calibration record | [configs/r1_7a_handeye_sample_pass.json](configs/r1_7a_handeye_sample_pass.json) |
| **Fail-Closed Hand-Eye Quality Auditor (+ Unit Tests)** | Zero-dependency Python auditor rejecting missing keys, `PENDING` status, >0.50 px error, >20 ms skew, bad URDF hash, and state spikes | [scripts/audit_handeye_calibration.py](scripts/audit_handeye_calibration.py) · [tests](scripts/test_audit_handeye_calibration.py) |
| **Strict Serial & URDF Pre-Flight Script (`set -euo pipefail`)** | Verifies `dialout` group, CPU arch, `/dev/ttyUSB*`, and exact `sha256sum -c` against an approved URDF checksum file | [scripts/verify_r1_7a_serial_and_urdf.sh](scripts/verify_r1_7a_serial_and_urdf.sh) |

## 3. Companion Unitree Open-Source Repositories (5-Repo Cluster)

- **Awesome Unitree Master Index (19 Official Repos + 5 Hardware Matrices)**: [awesome-unitree-sdk2-ros2](https://github.com/zbrteamo/awesome-unitree-sdk2-ros2)

- **Multi-Model Onboarding & G1 Selection Checklists**: [unitree-dev-onboarding-notes](https://github.com/zbrteamo/unitree-dev-onboarding-notes)

- **Unitree G1 EDU ROS 2 & Isaac Lab Quickstart**: [unitree-g1-ros2-isaaclab-quickstart](https://github.com/zbrteamo/unitree-g1-ros2-isaaclab-quickstart)

- **Unitree Go2 EDU ROS 2 Starter**: [unitree-go2-edu-ros2-starter](https://github.com/zbrteamo/unitree-go2-edu-ros2-starter)

## 4. Honest Engineering Boundaries & Official Specs

- **Standalone SDK vs. ROS 2**: `unitreerobotics/r1-7a_sdk` documents Ubuntu 20.04+ and serial transport. Running ROS 2 Humble on Ubuntu 22.04 is a project-scoped adapter layer, not an out-of-the-box claim on the standalone OEM SDK.

- **UniCalib v0.2.1 scope**: Official `UniCalib v0.2.1` live hand-eye documentation names `R1-A7-D`. For standalone **Unitree R1-7a**, run `UniCalib v0.2.1` in custom dataset mode with synchronized images, end-effector poses, and intrinsics unless a live hardware adapter is bench-verified.

- **Dual-arm PoC & platform split**: Dual-arm autonomous picking and box manipulation remain scoped R&D/PoC collaborations, not unmanned factory guarantees. Unitree Go2 / Go2-W stays on closed factory WebRTC outside remote SSH fleet automation.

## 5. Full Buying Guide, Product Specs & 1-on-1 Onboarding

- **Unitree R1-7a Official Product Page**: <https://www.lllrobots.com/en/products/r1-7a.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration>

- **Full R1-7a Arm SDK & Buying Guide (vs. Z1 / D2)**: <https://www.lllrobots.com/en/insights/unitree-r1-7a-arm-sdk2-buying-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration>

- **Request R1-7a / Dexterous Hand Quote & 1-on-1 Calibration Coaching**: <https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration&source=r1-7a>

- **Unitree Dex3-1 vs. Dex5-1 Dexterous Hands & LeRobot Integration Guide**: <https://www.lllrobots.com/en/insights/unitree-dex3-dex5-hands-lerobot-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration>

- **Unitree RobotSkills Guide (2026-12-01 `skills/r17a_bathroom_tidy/` R1-7a Update)**: <https://www.lllrobots.com/en/insights/unitree-robotskills-sdk-tier-agent-deployment-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration>

- **Related Guides & Live Demo**: [UniCalib & Teleimager Deep Guide](https://www.lllrobots.com/en/insights/unitree-unicalib-r1-7a-teleimager-hand-eye-calibration-guide.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) · [Interactive 3D System Demo](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) · [GUMA Robotics Shanghai Showroom](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=referral&utm_campaign=r1_7a_calibration) · WhatsApp Business: [+86 199 0379 9558](https://wa.me/8619903799558)

## 6. License

Code, configs, and scripts are licensed under the **MIT License** ([`LICENSE`](LICENSE)). Written documentation (`README.md` and `docs/`) is licensed under **CC BY 4.0** ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)). Contains zero credentials, internal hosts, or customer data.
