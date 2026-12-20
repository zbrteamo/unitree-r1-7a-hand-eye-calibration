# Unitree R1-7a Hand-Eye Calibration Auditor (`UniCalib v0.2.1` & `Teleimager`)

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration)
> **Custom Dev & Shanghai Showroom**: [**R1 / G1 Hand-Eye Calibration & Lab DAQ Dev**](https://www.lllrobots.com/daq.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r62&utm_campaign=unitree-r1-7a-hand-eye-calibration)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Unitree R1 / G1 EDU *(Go2 AIR/PRO lack low-level SDK2; B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | RGB-D extrinsics, AprilTag / ChArUco TF check |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

This repository directly provides a zero-dependency, fail-closed **UniCalib v0.2.1**, **Teleimager v2.1.2**, and **iStore v0.2.1-r1** hand-eye calibration auditor for 2026 **Unitree R1** and **Unitree G1** complete-robot laboratories. Maintained by **GUMA Robotics (Shanghai)**—builders of **Robots Studio**, **Motion Studio**, and **DAQ Center**—it separates `unitreerobotics/r1-7a_sdk` (Ubuntu 20.04+ C++ serial transport) from humanoid `unitree_sdk2`, aligns `UniCalib v0.2.1` custom dataset boundaries, and verifies 8 unit tests catching `PENDING` records, focus failures, reprojection drift (>0.50 px), camera-joint skew (>20 ms), URDF mismatches, and single-frame state spikes.

<!-- GUMA_OFFICIAL_STUDIO_BANNER:START -->
<div align="center">
  <a href="https://github.com/guma-robots/guma-unitree-devkit">
    <img src="https://www.lllrobots.com/assets/github-media/hero_banner_guma_unitree.png" alt="GUMA Unitree Toolkit — Real Unitree G1, H2-X, As2-W &amp; B2-Ex Open-Source Stack" width="100%">
  </a>
  <p>
    <strong>⭐ Upgrade to the All-in-One <a href="https://github.com/guma-robots/guma-unitree-devkit">GUMA Unitree Toolkit (<code>guma-unitree-devkit</code>)</a> — 8 Real-Robot Demo GIFs &amp; 1-Command CLI</strong><br>
    Unitree G1 Stage Choreography · G1-Boxing Battle · Autonomous Box Carrying · Quest 3 Whole-Body Teleop · 9-Layer Semantic SLAM · As2-W / B2-Ex Oilfield Patrol
  </p>
  <p>
    <a href="https://github.com/guma-robots/guma-unitree-devkit"><strong>⭐ Star guma-unitree-devkit</strong></a> ·
    <a href="https://github.com/guma-robots"><strong>GitHub Org (guma-robots)</strong></a> ·
    <a href="https://guma-robots.github.io/?utm_source=github&utm_medium=readme_banner_v2&utm_campaign=unitree-r1-7a-hand-eye-calibration"><strong>Open-Source Hub</strong></a> ·
    <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_banner_v2&utm_campaign=unitree-r1-7a-hand-eye-calibration"><strong>Zero-Login 3D Sandbox</strong></a>
  </p>
  <sub>Production consoles for genuine Unitree whole robots: <strong>Robots Studio</strong> &amp; <strong>Motion Studio</strong></sub>
</div>
<!-- GUMA_OFFICIAL_STUDIO_BANNER:END -->

<!-- R47_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_g1_box_carry.webp" alt="Unitree humanoid dexterous hand-eye manipulation 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_yuyuan_taichi_g1.webp" alt="Unitree humanoid balance showcase 2026"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>python3 -m unittest discover -s tests && PYTHONPATH=src python3 -m src.cli --help 2>/dev/null || ls -la</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-r1-7a-hand-eye-calibration"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R47_2026_VISUAL_HERO:END -->

<!-- TOP_SANDBOX_3D_CTA:START -->
## Featured UniCalib / Teleimager Guide, 3D Sandbox & 1080P Demos

- **Unitree Teleimager, UniCalib v0.2.1 & iStore v0.2.1-r1 Deep Guide**: [Read the Unitree Teleimager & UniCalib v0.2.1 Hand-Eye Calibration Guide](https://www.lllrobots.com/en/insights/unitree-unicalib-r1-7a-teleimager-hand-eye-calibration-guide.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-r1-7a-hand-eye-calibration) — step-by-step `iStore v0.2.1-r1` bring-up, `Teleimager v2.1.2` timestamp alignment, and `UniCalib v0.2.1` custom dataset verification for complete Unitree humanoid labs.

- **Zero-Login Real-Robot 3D Virtual Sandbox**: [Launch Robots Studio 3D Sandbox](https://www.lllrobots.com/studio-demo/?lang=en&utm_source=github&utm_medium=readme_top&utm_campaign=unitree-r1-7a-hand-eye-calibration) — test multi-robot LiDAR point-cloud scenes, navigation paths, and fleet workflows directly in your browser with zero account signup.

- **1080P Real-Robot Autonomous & Motion Demos**: [Watch Robots Studio 1080P Demos](https://www.lllrobots.com/en/studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-r1-7a-hand-eye-calibration) · [Explore Motion Studio 1080P Demos](https://www.lllrobots.com/en/motion-studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-r1-7a-hand-eye-calibration)
<!-- TOP_SANDBOX_3D_CTA:END -->

## 1. Complete-Robot Visual Reference & Global Lab Onboarding Flow

![Official Unitree R1 humanoid robot](https://www.lllrobots.com/assets/unitree_official/r1/card.webp)

## 2. Guides, Acceptance Templates & Fail-Closed Scripts

| Resource | What It Covers | Path |
| --- | --- | --- |
| **SDK Transport & ROS 2 Adapter Boundary** | `r1-7a_sdk` (Ubuntu 20.04+ Serial) vs. humanoid `unitree_sdk2` transport boundaries and ROS 2 adapter scoping | [docs/01-r1-7a-sdk-integration-and-arm-selection.md](docs/01-r1-7a-sdk-integration-and-arm-selection.md) |
| **UniCalib v0.2.1 & Teleimager Calibration Workflow** | Official live list (`R1-A7-D`) vs. custom dataset mode, `teleimager v2.1.2` sync, `iStore v0.2.1-r1`, and `#337/#339/#108` hygiene | [docs/02-unicalib-v021-hand-eye-calibration-workflow.md](docs/02-unicalib-v021-hand-eye-calibration-workflow.md) |
| **Bench Acceptance Checklist & Fail-Closed Audit** | Replacing `PENDING` fields with observed serial/firmware/URDF hashes before training or physical replay | [docs/03-bench-acceptance-checklist-and-fail-closed-audit.md](docs/03-bench-acceptance-checklist-and-fail-closed-audit.md) |
| **Bench Acceptance Template (`PENDING`)** | Starts in fail-closed `PENDING` state until observed bench telemetry and URDF SHA256 are recorded | [configs/r1_7a_handeye_acceptance_template.json](configs/r1_7a_handeye_acceptance_template.json) |
| **Sanitized Synthetic Passing Fixture** | Synthetic CI fixture (`synthetic_fixture: true`) demonstrating a complete passing calibration record | [configs/r1_7a_handeye_sample_pass.json](configs/r1_7a_handeye_sample_pass.json) |
| **Fail-Closed Hand-Eye Quality Auditor (8/8 Unit Tests)** | Zero-dependency Python auditor rejecting missing keys, `PENDING` status, >0.50 px error, >20 ms skew, bad URDF hash, and state spikes | [scripts/audit_handeye_calibration.py](scripts/audit_handeye_calibration.py) · [tests](scripts/test_audit_handeye_calibration.py) |
| **Strict Serial & URDF Pre-Flight Script (`set -euo pipefail`)** | Verifies `dialout` group, CPU arch, `/dev/ttyUSB*`, and exact `sha256sum -c` against an approved URDF checksum file | [scripts/verify_r1_7a_serial_and_urdf.sh](scripts/verify_r1_7a_serial_and_urdf.sh) |

### Quick Usage (Strictly Read-Only, Zero External Dependencies)

```bash
# 1. Run all 8 offline unit tests
python3 -m unittest discover -s scripts -p "test_*.py" -v

# 2. Audit the sanitized synthetic passing fixture (exits 0)
python3 scripts/audit_handeye_calibration.py --input configs/r1_7a_handeye_sample_pass.json

# 3. Verify fail-closed rejection on the unfilled PENDING template (exits 1)
python3 scripts/audit_handeye_calibration.py --input configs/r1_7a_handeye_acceptance_template.json
```

## 3. Companion Unitree Open-Source Repositories (9-Repo Cluster)

- **Awesome Unitree Master Index (39 EN Guides + 9 Open-Source Repos)**: [awesome-unitree-sdk2-ros2](https://github.com/guma-robots/awesome-unitree-robotics) · [GitHub Pages Index](https://guma-robots.github.io/)

- **Unitree Isaac Lab 3.0 Sim-to-Real Migrator (`v1.1.0`, 15/15 Tests)**: [unitree-isaaclab3-sim2real-migrator](https://github.com/guma-robots/unitree-sim2real-preflight-bench)

- **Unitree XR Teleoperation & `unitree_lerobot` Dataset Auditor (`v1.1.0`, 10/10 Tests)**: [unitree-xr-teleop-dataset-auditor](https://github.com/guma-robots/humanoid-daq-audit)

- **Unitree SDK2 & CycloneDDS Doctor (`v1.0.0`, 10/10 Tests)**: [unitree-sdk2-dds-doctor](https://github.com/guma-robots/unitree-cyclonedds-doctor)

- **Unitree URDF & MJCF Drift Auditor (`v1.0.0`, 10/10 Tests)**: [unitree-urdf-mjcf-drift-auditor](https://github.com/guma-robots/unitree-sim2real-preflight-bench)

- **Multi-Model Onboarding Notes & G1 / Go2 Starters**: [unitree-dev-onboarding-notes](https://guma-robots.github.io/) · [unitree-g1-ros2-isaaclab-quickstart](https://github.com/guma-robots/guma-unitree-devkit) · [unitree-go2-edu-ros2-starter](https://github.com/guma-robots/unitree-cyclonedds-doctor)

## 4. Honest Engineering Boundaries & Official Specs

- **Serial SDK vs. ROS 2**: `unitreerobotics/r1-7a_sdk` documents Ubuntu 20.04+ and serial transport. Running ROS 2 Humble on Ubuntu 22.04 is a project-scoped adapter layer, not an out-of-the-box claim on the OEM serial SDK.

- **UniCalib v0.2.1 & iStore v0.2.1-r1 Scope**: Official `UniCalib v0.2.1` live hand-eye documentation targets `R1-A7-D`. For custom Unitree R1 / G1 bench setups, run `UniCalib v0.2.1` in custom dataset mode with synchronized `Teleimager v2.1.2` frames, end-effector poses, and verified intrinsics until live hardware calibration is bench-signed.

- **Complete-Robot Deployment Boundary**: Dual-arm manipulation remains a scoped R&D/PoC collaboration rather than an unmanned factory guarantee. **Robots Studio** targets complete Unitree G1 EDU fleets, and Unitree Go2 / Go2-W stays on closed factory WebRTC outside remote SSH fleet automation.

## 5. Releases, Guides & 1-on-1 Lab Onboarding

- **Download Verified `v1.1.0` Release & Test Output**: <https://github.com/guma-robots/guma-unitree-devkit/releases>

- **Full Teleimager, UniCalib v0.2.1 & iStore v0.2.1-r1 Guide**: <https://www.lllrobots.com/en/insights/unitree-unicalib-r1-7a-teleimager-hand-eye-calibration-guide.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-r1-7a-hand-eye-calibration>

- **Unitree RobotSkills Agent Deployment Guide**: <https://www.lllrobots.com/en/insights/unitree-robotskills-sdk-tier-agent-deployment-guide.html?utm_source=github&utm_medium=referral&utm_campaign=unitree-r1-7a-hand-eye-calibration>

- **Request Complete Unitree R1 / G1 EDU / H2 Lab Quote & 1-on-1 Calibration Onboarding**: <https://www.lllrobots.com/en/contact.html?source=r1-edu&utm_source=github&utm_medium=referral&utm_campaign=unitree-r1-7a-hand-eye-calibration#rfq-form>

- **Interactive 3D Sandbox, Shanghai Showroom & Direct Desk**: [Robots Studio 3D Sandbox](https://www.lllrobots.com/studio-demo/?lang=en&utm_source=github&utm_medium=referral&utm_campaign=unitree-r1-7a-hand-eye-calibration) · [GUMA Robotics Shanghai Showroom](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=referral&utm_campaign=unitree-r1-7a-hand-eye-calibration) · WhatsApp Business: [+86 199 0379 9558](https://wa.me/8619903799558)

## 6. License

Code, configs, and scripts are licensed under the **MIT License** ([`LICENSE`](LICENSE)). Written documentation (`README.md` and `docs/`) is licensed under **CC BY 4.0** ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)). Contains zero credentials, internal hosts, or customer data.

<!-- DUAL-BRAND-HUB:START -->
## Canonical GUMA Open-Source Hub & Dual-Brand Desk

- **GUMA Open-Source Organization & Docs**: [guma-robots](https://github.com/guma-robots) · [Developer Hub](https://guma-robots.github.io/) · [Sim2Real Preflight Bench (HF)](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench)
- **Zero-Login Online Workbenches**: [Robots Studio](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-r1-7a-hand-eye-calibration) · [Motion Studio](https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-r1-7a-hand-eye-calibration) · [DAQ Center](https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-r1-7a-hand-eye-calibration)
- **New Hardware Procurement & Export (Shanghai GUMA Robotics Co., Ltd. · 400-160-6010)**: [Unitree R1/G1/Go2 Specs & Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-r1-7a-hand-eye-calibration) · [GoomRobot Export Portal](https://goomrobot.com/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-r1-7a-hand-eye-calibration)
- **48-Point Pre-Owned Robot Inspection & Valuation (JiFuBao / Guangzhou Xiawa Technology Co., Ltd. · 400-110-1606)**: [48-Point Video Inspection Guide](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-r1-7a-hand-eye-calibration)
<!-- DUAL-BRAND-HUB:END -->
