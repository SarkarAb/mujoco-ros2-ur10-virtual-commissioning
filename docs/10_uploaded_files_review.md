# Review of uploaded source files (December 2026)

This review was made by **static inspection only**. Uploaded scripts were not executed and no URSim/MoveIt controller session was run.

| Uploaded item | Finding | Publication treatment |
|---|---|---|
| `new1.py` | Contains `ROBOT_WORLD_BASE_Z = 0.99`, `SCREW_TIME = 0.90`, and the 18-point screw pattern. These settings agree with the **final thesis**. | Saved byte-for-byte in ignored `local_private/new1.py`; candidate source, **not an execution proof**. |
| `caseA.py` | Contains `ROBOT_WORLD_BASE_Z = 0.90`, `SCREW_TIME = 3.00`. This is a different, earlier parameter configuration. | Saved in ignored `local_private/caseA.py` as development history; do not use for final result claims. |
| `run_validation.sh` | Uses `scaled_joint_trajectory_controller`, starts `case1_action_runner.py`, and includes a real-robot mode. Its required runner was **not uploaded**; controller name differs from the thesis `passthrough_trajectory_controller`. | Saved in ignored `local_private/run_validation.sh`; **do not execute**. Not a substitute for the final runner. |
| `ur10_postprocessor_new1_v3.py:Zone.Identifier` | A 25-byte Windows `[ZoneTransfer]` metadata stream, not Python source. | Omitted. |
| `ur10_postprocessor.py` | Valid 89-line Python geometry helper containing frame conversion, screw grid and process references. No MoveIt runner or URScript generator. | Reviewed, held only in separate private archive until release permission is confirmed. |
| `new project update(1).mp4` | MuJoCo cell/screw-driving visualization, approximately 51.37 seconds. | Full video private; still image for preview. |
| `Thesis video.mp4` | URSim GUI recording of simulated robot movement, approximately 105.54 seconds. | Full video private; still image for preview. |

## Provenance and environment

The thesis' final experiment used an original UR10, WSL2 / Ubuntu 24.04, ROS 2 Jazzy, MoveIt 2, Docker URSim 3.15.8, and the passthrough trajectory controller. The `new1.py` parameters align with the thesis' final source. The thesis **also** requires a full postprocessor/trajectory runner implementation. The uploaded `ur10_postprocessor.py` is only a geometry-and-frame core; `new1_complete_mujoco_motion.py` is not present (actual final MoveIt 2 and URSim goal runner).

**Important difference:** AST checks of `SCREW_TIME`, base height and 18 points are *necessary sanity checks*, not proof that the uploaded MuJoCo simulator runs, that ROS 2 can plan all 129 paths, or that URSim accepts the trajectory. The thesis' final PASS numbers come from the historical research, not a new verification run.

## Run the safe source audit

```bash
python3 scripts/audit_local_sources.py --json
```

This reads the source AST and prints the relevant constants **without importing `mujoco` or executing the scripts**. Private source files are omitted entirely from this public-review ZIP. `.gitignore` additionally excludes `local_private/` if you keep source locally.

To inspect Git ignore rules:

```bash
git check-ignore -v local_private/new1.py
```

After permission to release and code review, copy only the expressly approved and sanitized files into `public_source/` and explain the license, dependencies and origin. Do not copy wholesale into a public repo without confirming intellectual-property and third-party rights.

## Missing files before true end-to-end rerun

1. **Received:** the geometry-only `ur10_postprocessor.py`. Its full trajectory-planning/URScript generation logic was not supplied.
2. `new1_complete_mujoco_motion.py` implementing MoveIt 2 planning, 131-segment assembly and passthrough controller execution.
3. Original planning summary, trajectory timeline CSV and final execution logs for independent verification.
4. Exact URSim network/launcher configuration, compatible URDF assets and package revisions.

**Never use** `run_validation.sh real` or any physically connected execution command as a shortcut. Real commissioning requires independent safety and calibration work.
