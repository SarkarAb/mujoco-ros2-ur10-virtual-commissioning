# MuJoCo to UR10: Trajectory Transfer & Controller-Level Virtual Commissioning

**Author:** Abdullah Bin Masood · **Master's thesis:** October 2026 · Free University of Bozen-Bolzano

**Focus:** Industrial robotics · ROS 2 Jazzy · MoveIt 2 · MuJoCo · Python · Ubuntu 24.04 / WSL2 · Universal Robots driver · Docker URSim

> **What is published here?** A clear technical walkthrough of the author's *documented* thesis workflow, a small independently tested, synthetic task-data/coordinate-transform demonstration, and a reproducibility checklist. After the original PDF was uploaded, **two MuJoCo source variants** and an earlier ROS launcher script were provided separately. Original source is **not included in this public-review archive**. It is held in a separate private archive for inspection and permission review. A **geometry-only `ur10_postprocessor.py`** has now been supplied privately and inspected. It is not the full trajectory-generation or URScript version. The final MoveIt/URSim runner has **not** been supplied. This companion repository does **not** reproduce the final 897-point motion plan. Treat the results below as historical thesis results, not outputs of this example code.

## Project overview

The thesis investigated transferring an 18-position UR10 screw-fastening process from the MuJoCo physics simulator into a controller-compatible Universal Robots simulation environment. Instead of directly converting MuJoCo MJCF to URDF, the pipeline transfers **task geometry and process semantics**, while using the official Universal Robots ROS 2 model for planning and control.

```mermaid
flowchart TD
  A[MuJoCo source task - new1.py] --> B[Extract task geometry and timing]
  B --> C[Postprocess world to UR base and TCP offset]
  C --> D[ROS 2 Jazzy and MoveIt 2 - UR10]
  D --> E[Cartesian operational moves and joint-space home moves]
  E --> F[Insert process dwells and reconstruct timestamps]
  F --> G[One FollowJointTrajectory goal]
  G --> H[Universal Robots ROS 2 driver]
  H --> I[Docker URSim 3.15.8 - simulated controller]
  I --> J[Action result and historical execution logs]
```


## Visual previews from uploaded project videos

The author supplied two MP4 recordings. Still frames below are **previews only** and **not controller pass/fail logs**. Review these screenshots for employer/university publication permission before pushing the repository publicly. Full videos are deliberately **not included** in the GitHub-ready package.

| MuJoCo screw-driving workcell | URSim simulated UR10 controller |
|---|---|
| ![MuJoCo workcell preview](assets/mujoco_simulation_preview.jpg) | ![URSim interface preview](assets/ursim_simulation_preview.jpg) |

- `new project update(1).mp4` (51.37 s) shows the industrial-cell MuJoCo visualization.
- `Thesis video.mp4` (105.54 s) shows an animated URSim controller/interface, **not** the numeric action result.
- Add a hosted demo-video link to this section once you have permission to publish the complete recordings.

## Current upload / source audit (December 2026)

**Received:** `new1.py` (final-setting candidate), `caseA.py` (different development configuration), `run_validation.sh` (older launcher), `ur10_postprocessor.py` (geometry-only), and both videos. **Not received:** `new1_complete_mujoco_motion.py` final runner, raw 897-point trajectory file and original action-result logs.

The valid `ur10_postprocessor.py` defines `world_to_base`, `screw_surface`, the 18-position grid, a 0.220 m screwdriver TCP offset, and a 118.090 s reference value. It **does not** generate executable trajectories or URScript. See [upload review](docs/10_uploaded_files_review.md) and [postprocessor inspection](docs/11_postprocessor_video_review.md).

**GitHub owner:** [SarkarAb](https://github.com/SarkarAb). Proposed repository: `mujoco-ros2-ur10-virtual-commissioning`. It must be created and pushed by the account owner; its existence has not been verified.

## Results reported in the thesis

| Measure | Historical final result |
|---|---:|
| Screw positions | **18** (6 × 3 grid) |
| Total motion segments | **131** |
| Cartesian operational motions | **129** |
| Joint-space home transitions | **2** |
| Timed joint points | **897** |
| All 129 Cartesian path fractions | **1.000** |
| Planned trajectory end time | **111.740 s** |
| URSim scaled trajectory execution | **112.637403 s** |
| MuJoCo full-process reference | **118.090 s** |
| ROS action acceptance to result | **120.413 s** |
| Complete host action-call wall time | **120.428 s** |
| Controller error code | **0 (PASS)** |

**Limit of validation:** One successful *simulated controller* execution. No physical UR10, real fastening torque, safety validation, or production PLC/feeder integration. Different timing values refer to different measurement boundaries and do not establish cycle-time optimisation.

## Quick start: offline reference demo (no ROS required)

```bash
# Inside Ubuntu/WSL, in this repository folder
sudo apt update
sudo apt install -y python3-venv python3-pip git
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest -q
python -m ur10_transfer.cli export-demo --output generated/illustrative_targets.json
python -m ur10_transfer.cli check-demo generated/illustrative_targets.json
python -m ur10_transfer.cli check-goal examples/format_only_joint_goal.json
```

Once ROS 2 Jazzy is installed, `python3 scripts/ros2_goal_message_preview.py examples/format_only_joint_goal.json` additionally constructs a **ROS FollowJointTrajectory goal in memory**, without sending any action or contacting a controller. This validates the ROS message representation, not the physical motion.

The `illustrative_geometry.json` file uses the documented 6 × 3 grid, UR base pose, tool length, and offsets, **but intentionally uses a synthetic workpiece centre**. Generated XYZ positions are **not real controller waypoints**, have no inverse kinematics or collision check, and must not be sent to a robot. The format-only trajectory sample contains stationary example points rather than the thesis 897-point trajectory.

## Step-by-step full environment instructions

| Step | Guide | Outcome |
|---|---|---|
| 1 | [Start here](docs/00_start_here.md) | Understand demo vs thesis and confidentiality |
| 2 | [Windows + WSL2 + Git](docs/01_windows_wsl_git.md) | Ubuntu 24.04 working inside Windows |
| 3 | [ROS 2 Jazzy and Python](docs/02_ros2_jazzy.md) | ROS 2 desktop and tests working |
| 4 | [Docker URSim, driver and MoveIt 2](docs/03_ursim_ros_moveit.md) | Simulated UR10 driver connected to MoveIt |
| 5 | [Thesis transfer algorithm](docs/04_pipeline.md) | Understand MuJoCo -> geometry -> MoveIt -> URSim |
| 6 | [Results and acceptance criteria](docs/05_results.md) | Distinguish planning PASS and controller PASS |
| 7 | [Publish on GitHub](docs/06_publish_github.md) | Commit, authenticate and push your repository |
| 8 | [Troubleshooting](docs/07_troubleshooting.md) | Diagnose common WSL/Docker/ROS failures |
| 9 | [Publication checklist](docs/08_publication_checklist.md) | Protect IP and present credible evidence |

## Original experiment program flow (requires original code)

The thesis identifies these original files; the **`new1.py` candidate source is now present only in private review**, but the supplied geometry-only postprocessor and final MoveIt 2 runner have different availability:

```text
new1.py                       MuJoCo source; candidate under local_private/ (Git ignored)
ur10_postprocessor.py          Supplied geometry-only frame-math version (PRIVATE; not executable runner)
new1_complete_mujoco_motion.py  MoveIt 2 planning, dwell/timing, trajectory, URSim (MISSING)
```

With these originals available locally *and* the exact simulator stack operational, the thesis documented these commands:

```bash
source /opt/ros/jazzy/setup.bash
python3 new1_complete_mujoco_motion.py --plan-only --screws 18 2>&1 | tee thesis_logs/new1_plan_18.log
python3 new1_complete_mujoco_motion.py --execute --screws 18 2>&1 | tee thesis_logs/new1_final_18_execution.log
```

Do **not** run the execute command until you have read `docs/03_ursim_ros_moveit.md`, validated the plan, checked that the endpoint is **URSim only**, and reviewed the actual runner source. This repository deliberately does not automate physical robot control.

## Review of newly uploaded real source scripts

- [Uploaded-source audit and discrepancies](docs/10_uploaded_files_review.md) explains why **`new1.py`** is consistent with the final 0.90 s thesis setting, why **`caseA.py`** is a different development version, and why the provided `run_validation.sh` must **not** be executed as-is.
- `local_private/` is intentionally **absent** from the public-review ZIP. The private archive contains the uploaded source for your separate inspection. The directory is also excluded by `.gitignore`.
- The 25-byte Windows `:Zone.Identifier` metadata file was omitted. A separate, valid 89-line geometry-only `ur10_postprocessor.py` has since been supplied and inspected privately.
- `scripts/audit_local_sources.py` statically checks the uploaded Python constants, without running a simulation.

```bash
python3 scripts/audit_local_sources.py --json
```

Do **not** run the old `run_validation.sh` as a substitute for the final thesis runner. It calls a missing `case1_action_runner.py`, uses a different trajectory controller, and contains a real-robot mode.

## Project directory

```text
README.md                      This summary
src/ur10_transfer/             Tested illustrative Python transform + validation utilities
examples/                      Synthetic demo input, stationary goal schema, historical thesis metrics
tests/                         Offline tests
scripts/                       Safe environment-version inventory tool
docs/                          Detailed Windows/WSL -> controller -> GitHub guide
original_code/README.md         Which original experiment scripts are missing
local_private/                  Not included; EXCLUDED by .gitignore if added locally
docs/10_uploaded_files_review.md  Static review and outstanding requirements
evidence/README.md              Which raw machine-generated results are missing
.github/workflows/              Offline Python CI tests (no ROS/controller run)
```

## Source provenance and publication policy

The thesis describes industrial data as anonymised and indicates complete original software was retained privately, with third-party/confidentiality restrictions. Therefore this first public-ready companion intentionally excludes source code, actual workcell data, raw logs, thesis PDF, passwords and partner assets. Before releasing any originals, obtain the necessary permission and replace the synthetic example with properly sanitized, independently reviewable material. See [the publication checklist](docs/08_publication_checklist.md).

**Safety:** Simulated-controller validation is not physical commissioning. Never deploy example paths to a real robot or use them to bypass controller safety mechanisms.

## Official technical references

See [docs/09_sources.md](docs/09_sources.md) for links to Microsoft, Canonical, ROS 2, Universal Robots, Docker and GitHub documentation. The repository's standalone Python demo requires only Python 3.10+ and can run without ROS.
