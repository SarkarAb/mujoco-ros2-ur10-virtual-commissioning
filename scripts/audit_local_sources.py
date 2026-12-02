#!/usr/bin/env python3
"""Static source audit; safely reads files without importing or executing them.

Usage: python3 scripts/audit_local_sources.py
       python3 scripts/audit_local_sources.py --json
"""
import argparse
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOINTS = (
    "shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint",
    "wrist_1_joint", "wrist_2_joint", "wrist_3_joint",
)


def audit_python_source(path):
    """Extract a few source-level constants via AST, without evaluating code."""
    path = Path(path)
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    selected = {"SCREW_TIME", "ROBOT_WORLD_BASE_Z", "SCREW_POINTS_LOCAL",
                "UR10_JOINT_NAMES", "PICK_WAIT_TIME", "SCREWDRIVER_SHAFT_LENGTH",
                "SCREWDRIVER_TIP_LENGTH"}
    values = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in selected:
                    try:
                        values[target.id] = ast.literal_eval(node.value)
                    except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
                        values[target.id] = "NON_LITERAL"
    screws = values.get("SCREW_POINTS_LOCAL")
    joints = values.get("UR10_JOINT_NAMES")
    return {
        "file": path.name,
        "exists": True,
        "screw_time_s": values.get("SCREW_TIME"),
        "robot_base_z_m": values.get("ROBOT_WORLD_BASE_Z"),
        "screw_positions": len(screws) if isinstance(screws, list) else None,
        "ur_joint_order_matches": tuple(joints) == JOINTS if isinstance(joints,list) else None,
        "pickup_dwell_s": values.get("PICK_WAIT_TIME"),
        "tcp_length_m": round(values["SCREWDRIVER_SHAFT_LENGTH"]+values["SCREWDRIVER_TIP_LENGTH"], 6)
            if isinstance(values.get("SCREWDRIVER_SHAFT_LENGTH"), (int,float))
            and isinstance(values.get("SCREWDRIVER_TIP_LENGTH"), (int,float)) else None,
        "matches_final_thesis_source_settings": (
            values.get("SCREW_TIME") == 0.9
            and values.get("ROBOT_WORLD_BASE_Z") == 0.99
            and isinstance(screws,list) and len(screws) == 18
        ),
    }


def review_validation_shell(path):
    """Report plain-text checks only. NEVER execute this script."""
    text = Path(path).read_text(encoding="utf-8")
    return {
        "calls_missing_case1_action_runner_py": "case1_action_runner.py" in text,
        "checks_scaled_controller_not_final_passthrough": (
            "scaled_joint_trajectory_controller" in text
            and "passthrough_trajectory_controller" not in text
        ),
        "has_real_robot_mode": "real)" in text,
        "recommended": "ARCHIVE_ONLY_DO_NOT_RUN",
    }


def run():
    reports = {}
    for n in ("new1.py", "caseA.py"):
        p=ROOT/"local_private"/n
        reports[n] = audit_python_source(p) if p.is_file() else {"exists":False}
    p=ROOT/"local_private"/"run_validation.sh"
    reports["run_validation.sh"] = review_validation_shell(p) if p.is_file() else {"exists":False}
    reports["postprocessor_received"] = False
    reports["final_moveit_runner_received"] = False
    return reports


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json",action="store_true",help="Print JSON")
    args=ap.parse_args()
    r=run()
    if args.json:
        print(json.dumps(r,indent=2))
    else:
        for k,v in r.items():
            print(f"{k}: {v}")
        print("\nThis audit is static. It proves neither motion-planning success nor controller execution.")
