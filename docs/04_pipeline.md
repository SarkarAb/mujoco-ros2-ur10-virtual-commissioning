# 4. Engineering method: MuJoCo source -> MoveIt 2 -> URSim

This chapter reconstructs **the procedure documented in Abdullah Bin Masood's thesis**, not a copy of the original source code. The original source itself is **not included**. Any code in `src/ur10_transfer` is a new educational implementation of a *subset* (frame conversion, geometry export and structural checks).

## Overview of the original experimental components

| Original thesis file | Actual role |
|---|---|
| `new1.py` | MuJoCo source workcell, UR10 process, 18 screws, timing and sequence |
| `ur10_postprocessor.py` | Source task values, world-to-UR-base transformation, TCP compensation |
| `new1_complete_mujoco_motion.py` | Robot-side MoveIt 2 planning, dwell/timing construction, validity checks and URSim action result |

## Stage 1: freeze the simulation source

- UR10 in a simulated production cell with conveyor, fixture, guarded area and human load/clearance phase.
- 18 screw fastening positions in a **6 × 3** pattern.
- Two screw-supply bucket locations. Screws 1-9 take Bucket 1; after screw 9 the tool is changed; screws 10-18 use Bucket 2.
- A dedicated screwdriver spindle is responsible for screw rotation; the robot arm must hold its position during tightening.
- The full source reference is **118.090 s** (includes human, conveyor and preparation phases, not simply UR10 trajectory time).

The published thesis describes source simulator script `new1.py`. Preserve its exact local version/hash when permitted and never independently invent controller target coordinates.

## Stage 2: extract task-level geometry (do NOT convert all MJCF to URDF)

The thesis explicitly chose the **official ROS 2 UR10 model** for the controller side. The MuJoCo application only supplies transferable manufacturing task data: screw positions, buckets, tool-change station, home reference, TCP, source timing and event order.

Six x-coordinates (metres):

```text
[-0.200, -0.120, -0.040, +0.040, +0.120, +0.200]
```

Three y-coordinates (metres):

```text
[-0.065, 0.000, +0.065]
```

Screw surface world position is reconstructed relative to a workpiece-centre position:

```text
p_surface_world(i) = p_workpiece_center_world + [x_i, y_i, 0]
```

The actual industrial workpiece-centre coordinates are NOT included in this repository. For the offline demo, a clearly marked **synthetic** centre is used.

## Stage 3: convert world frame to UR10 base frame

Documented source robot base pose:

```text
translation_world = [0.55, 0.50, 0.99] m
base_yaw = -pi/2 rad
```

Frame transformation (the thesis Eq. 3.7):

```text
p_UR_base = transpose(R_z(base_yaw)) @ (p_world - base_translation_world)
```

Check the inverse:

```text
p_world_check = base_translation_world + R_z(base_yaw) @ p_UR_base
```

A successful round-trip reproduces the original p_world up to floating point tolerance. The demo implementation of this step is in `src/ur10_transfer/frames.py`.

## Stage 4: account for the screwdriver tool centre point (TCP)

The thesis reports a **0.220 m screwdriver flange-to-tip distance**, assembled from `0.165 + 0.055 m`. For the downward tool orientation in the source application, the controller-side `tool0` / flange target must compensate this distance so the *tip* reaches the surface. The illustrative vertical example computes flange z = tip z + 0.220 m; a real rotated tool requires rigid-body pose mathematics, not this simplification.

Source tool-tip offsets above the workpiece surface:

| Motion target | z offset |
|---|---:|
| Approach | 0.300 m |
| Pre-position | 0.140 m |
| Screw depth | 0.020 m |

For every screw generate tip targets, compensate TCP, then transform flange targets into the UR10 base frame.

## Stage 5: generate MoveIt 2 Cartesian operational paths

**Requires the ORIGINAL runner; not implemented by this companion.** The thesis uses `/compute_cartesian_path` with:

```text
Planning frame                base
Planning group                ur_manipulator
Controlled link               tool0
Maximum Cartesian step        0.005 m
Minimum accepted fraction     0.95
Consecutive joint jump guard  0.30 rad
Collision avoidance           enabled
Segment settle time           0.000 s
```

The final reported 129 operational Cartesian requests each reached **fraction 1.000**. Planning starts from the final joint state of the *previous* segment, instead of resetting at every screw. Trajectory joints must be reordered consistently to the 6-joint UR convention before concatenation.

### Why home transitions were different

A development-stage initial Cartesian home request completed only **54.7%**. The MuJoCo source did not require a straight-line TCP path for this move: it solved a target configuration and interpolated joints. The final controller-side workflow therefore used **joint-space** initial and final home transitions, preserving the source task meaning.

Recorded joint configurations (radians):

```text
ready = [0.0, -1.35, 1.55, -1.75, -1.57, 0.0]
home  = [2.7193, -2.1061, 2.3022, -1.7669, -1.5708, 1.1485]
```

These are historical source configurations, not commands that should be applied without safety checks.

## Stage 6: reconstruct process timing and stationary waits

MoveIt 2 returns local timestamps for each planned segment. The runner rescales every segment's time to the commanded duration from the frozen source process, then adds a global time offset:

```text
t_segment_scaled = (t_local / t_segment_last) * t_commanded
t_global = t_previous_events + t_segment_scaled
```

Stationary dwell events copy the previous six joint positions while advancing time. This reproduces pickup/tightening/tool-change process waits without rotating the UR10 wrist during the spindle operation.

| Source timing used in controller trajectory | Time |
|---|---:|
| Initial home-tip joint move | 1.20 s |
| Bucket approach | 1.00 s |
| Down move | 0.55 s |
| Pickup dwell | 0.18 s |
| Retract | 0.45 s |
| Screw approach | 1.00 s |
| Tightening dwell | 0.90 s |
| Tool-change dwell | 1.10 s |
| Final return home | 1.10 s |

## Stage 7: assemble one trajectory

The resulting **131 motion segments** are:

- 18 screw cycles × 7 Cartesian motions = 126;
- one tool-change stage = 3 Cartesian motions;
- initial and final home motions = 2 joint-space motions.

Stationary dwells are timed points, not additional *motion segments*. The final reported result contains **897 time-parameterised joint points** with one monotonically increasing `time_from_start` sequence.

## Stage 8: plan-only structural checks

The thesis runner verifies:

1. Non-empty trajectory.
2. Six joint coordinates per point.
3. Correct joint names/order.
4. Finite numerical values.
5. Consecutive joint jumps under 0.30 rad threshold.
6. Strictly increasing timestamps.
7. Complete source process order and tool-change after screw 9.
8. The expected final planned trajectory duration.

The local helper `python -m ur10_transfer.cli check-goal examples/format_only_joint_goal.json` checks a few of these structural rules on a **format-only stationary example**. It has no ROS 2, no collision checking, and no controller connection. It is not a substitute for the original runner.

## Stage 9: controller state and action interface

After URSim and the driver are ready:

```text
controller: passthrough_trajectory_controller
action: /passthrough_trajectory_controller/follow_joint_trajectory
action type: control_msgs/action/FollowJointTrajectory
```

The final thesis runner checked `robot_program_running`, controller activation and action-server availability. On the final run the External Control program was inactive; a resend service successfully reactivated it before sending the trajectory.

## Stage 10: send **one** goal and collect evidence

The original runner puts all 897 joint points into a single action goal, waits for acceptance and final result, then records controller code and elapsed times. The final URSim run returned error code **0**, which is a controller-level virtual commissioning PASS.

**Do not claim:** physical fastening, real torque, full collision-volume safety, calibrated on-hardware path, a digital twin with live physical feedback, or verified minimum cycle time. None of these were established by the controller simulation.
