"""Create an illustrative task-target export, not a MoveIt robot trajectory.

The 6x3 grid and 0.220-m TCP are described in the thesis. The example
workpiece centre is synthetic; it is NOT taken from the industrial workcell.
The script does not use or require ROS, MoveIt or a robot controller.
"""
from __future__ import annotations

import math
from .frames import downward_tool_flange_from_tip, world_to_base, base_to_world


def export_demo_task(config: dict) -> dict:
    if config.get("data_classification") != "SYNTHETIC_ILLUSTRATIVE":
        raise ValueError("This educational exporter requires explicitly synthetic input data")
    base = config["robot_base_position_world_m"]
    yaw = math.radians(float(config["robot_base_yaw_deg"]))
    center = config["synthetic_workpiece_center_world_m"]
    tcp_m = float(config["tcp_length_m"])
    x_values = config["grid_local_x_m"]
    y_values = config["grid_local_y_m"]
    offsets = config["tip_z_offsets_m"]
    results = []
    for y in y_values:
        for x in x_values:
            index = len(results) + 1
            surf = [center[0]+x, center[1]+y, center[2]]
            target = {"screw": index, "grid_local_xy_m": [x, y], "surface_world_m": surf, "poses": {}}
            for label in ("approach", "preposition", "depth"):
                tip = [surf[0], surf[1], surf[2] + float(offsets[label])]
                flange = downward_tool_flange_from_tip(tip, tcp_m)
                base_xyz = world_to_base(flange, base, yaw)
                inverse = base_to_world(base_xyz, base, yaw)
                if max(abs(a - b) for a,b in zip(inverse, flange)) > 1e-10:
                    raise RuntimeError("Frame round-trip failed")
                target["poses"][label] = {"tip_world_m": tip,
                                          "flange_world_m": list(flange),
                                          "flange_ur_base_m": list(base_xyz)}
            results.append(target)
    return {
        "warning": "ILLUSTRATIVE geometry only. Not a real MoveIt trajectory, robot instruction, or production-ready path.",
        "source": "Derived from thesis equations; workpiece centre is an invented demo value.",
        "frame": "ur_base",
        "tcp_orientation_assumption": "vertically downward; constant orientation",
        "screws": results,
        "process_order": [{"stage": "screws_1_to_9", "bucket": 1},
                          {"stage": "tool_change_after_screw_9"},
                          {"stage": "screws_10_to_18", "bucket": 2},
                          {"stage": "joint_space_return_home"}],
        "limitations": ["No IK", "No MoveIt 2", "No collision checking", "No controller execution",
                        "No process waits or timing", "No real hardware validation"]
    }


def validate_demo_targets(payload: dict) -> None:
    screws = payload.get("screws", [])
    if len(screws) != 18:
        raise ValueError(f"Expected 18 screws; got {len(screws)}")
    if [v.get("screw") for v in screws] != list(range(1, 19)):
        raise ValueError("Screw order is incomplete or inconsistent")
    for screw in screws:
        for key in ("approach", "preposition", "depth"):
            xyz = screw["poses"][key]["flange_ur_base_m"]
            if len(xyz) != 3 or not all(math.isfinite(float(z)) for z in xyz):
                raise ValueError(f"Invalid base-frame target for screw {screw['screw']} / {key}")
