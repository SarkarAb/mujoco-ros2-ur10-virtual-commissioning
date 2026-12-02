"""Offline structural validation of an already-planned FollowJointTrajectory.

No network connections or hardware actions. Passing these checks does NOT
prove dynamic feasibility, clearance, controller readiness, or physical safety.
"""
from __future__ import annotations
import math

UR_JOINTS = ["shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint",
             "wrist_1_joint", "wrist_2_joint", "wrist_3_joint"]


def validate_joint_goal(data: dict, max_joint_step_rad: float = 0.30) -> dict:
    joints = data.get("joint_names")
    if joints != UR_JOINTS:
        raise ValueError("Joint names/order do not match expected six UR10 joints")
    points = data.get("points")
    if not isinstance(points, list) or not points:
        raise ValueError("Trajectory has no points")
    last_time = -1.0
    last_positions = None
    for n, point in enumerate(points):
        q = point.get("positions_rad")
        try:
            t = float(point["time_from_start_s"])
        except (KeyError, ValueError, TypeError) as err:
            raise ValueError(f"Point {n} has no valid time") from err
        if not isinstance(q, list) or len(q) != 6 or not all(isinstance(v, (int,float)) and math.isfinite(v) for v in q):
            raise ValueError(f"Point {n} does not contain six finite joint positions")
        if not math.isfinite(t) or t <= last_time or t < 0:
            raise ValueError(f"Point {n} timestamp is nonmonotonic")
        if last_positions is not None:
            jump = max(abs(a-b) for a,b in zip(q, last_positions))
            if jump > max_joint_step_rad + 1e-10:
                raise ValueError(f"Point {n} has consecutive joint jump of {jump:.6f} rad")
        last_positions, last_time = q, t
    return {"validated": True, "points":len(points), "final_time_s": last_time,
            "disclaimer": "Structural checks only; no MoveIt, physics, collision, controller or safety verification."}
