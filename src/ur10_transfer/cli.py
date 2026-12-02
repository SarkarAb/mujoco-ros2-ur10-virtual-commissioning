"""Simple CLI for the illustrative thesis companion repository."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .task import export_demo_task, validate_demo_targets
from .trajectory import validate_joint_goal


def main(argv=None):
    p = argparse.ArgumentParser(description="UR10 thesis companion: offline demonstrations only")
    sub = p.add_subparsers(dest="command", required=True)
    exp = sub.add_parser("export-demo", help="export synthetic frame-converted task targets")
    exp.add_argument("--config", default="examples/illustrative_geometry.json")
    exp.add_argument("--output", default="generated/illustrative_targets.json")
    check = sub.add_parser("check-demo", help="validate the 18-target illustrative export")
    check.add_argument("path")
    goal = sub.add_parser("check-goal", help="validate an existing joint trajectory JSON")
    goal.add_argument("path")
    args = p.parse_args(argv)
    if args.command == "export-demo":
        data = export_demo_task(json.loads(Path(args.config).read_text(encoding="utf-8")))
        validate_demo_targets(data)
        dest = Path(args.output)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Generated {len(data['screws'])} ILLUSTRATIVE screw targets -> {dest}")
        print("STOP: task-space demo only, NOT a robot trajectory or ROS 2 execution.")
    elif args.command == "check-demo":
        data = json.loads(Path(args.path).read_text(encoding="utf-8"))
        validate_demo_targets(data)
        print(f"PASS: {len(data['screws'])} illustrative screw targets passed geometry/structure checks")
    elif args.command == "check-goal":
        data = json.loads(Path(args.path).read_text(encoding="utf-8"))
        print(json.dumps(validate_joint_goal(data), indent=2))

if __name__ == "__main__":
    main()
