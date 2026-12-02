# Start here: what is in this GitHub project?

## Thesis and target setup

- Thesis title: **MuJoCo-to-UR10 Trajectory Transfer and Controller-Level Virtual Commissioning**.
- Author: Abdullah Bin Masood, Free University of Bozen-Bolzano, October 2026.
- Host: Windows with Ubuntu 24.04 on WSL2.
- ROS version: ROS 2 Jazzy, plus MoveIt 2 and ros2_control.
- UR robot: original UR10 (CB3-series controller simulator), not UR10e.
- Controller: Docker-based URSim **3.15.8**.
- Planning endpoint: official Universal Robots ROS 2 driver and `passthrough_trajectory_controller`.

The **thesis** establishes a successful 18-screw virtual commissioning sequence. The **downloaded repository** contains explanatory documents, structural checks and an *offline educational demonstration*. These are not the same thing.

## Three different proof levels

1. **Source/task preservation:** workpiece, 6x3 grid, 2 buckets, tool change after screw 9, TCP, timing.
2. **Planning:** 129 Cartesian operational segments, two joint-space home moves, globally valid trajectory, stationary dwell points.
3. **Controller:** complete FollowJointTrajectory action accepted and completed by URSim with code 0.

The only fully executable part here is the **offline reference demonstration** of coordinate transfer and message-structure validation. The ROS 2 + URSim setup steps are documented, but the original three thesis implementation scripts and raw logs are not attached.

## Recommended publication milestones

**Milestone A**: Publish documentation + synthetic reference code + historical thesis results with honest provenance.

**Milestone B**: Add sanitized video screenshots, presentation slides and diagrams that are your own and cleared for publication.

**Milestone C**: If permission is granted, upload approved original scripts and processed raw logs, update installation versions, and rerun the real experiment in URSim.

**Milestone D**: Add CI for independent code-level tests and manually verify URSim action results. Do not equate GitHub CI PASS with URSim controller PASS.

## Prerequisites

Windows 11 or supported Windows 10, hardware virtualization enabled, enough memory for WSL2 + Docker + ROS visualization, administrator access for WSL installation, a GitHub account, and a stable Internet connection for ROS/Docker installation.

**No physical robot should be connected or used during this guide.**

## New local source files

If using the updated archive, see [the upload review](10_uploaded_files_review.md) for the real `new1.py`, older `caseA.py`, legacy validation launcher and still-missing MoveIt runner. They are in Git-ignored `local_private/`; no ROS execution has been carried out on those uploads.
