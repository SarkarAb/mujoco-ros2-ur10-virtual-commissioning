#!/usr/bin/env python3
"""Assemble, but NEVER send, a ROS 2 FollowJointTrajectory goal.

Input must be an already planned six-joint path with timestamps, e.g. the
format-only stationary example or a REAL trajectory produced by a MoveIt runner.
This tool does no IK, planning, collision checking, execution or controller IO.

Run only after ROS 2 Jazzy setup: python3 scripts/ros2_goal_message_preview.py FILE.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

# This script can be run from the checked-out repo without pip installation.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from ur10_transfer.trajectory import validate_joint_goal


def duration_from_seconds(seconds: float):
    from builtin_interfaces.msg import Duration
    sec = int(seconds)
    nanosec = int(round((seconds - sec) * 1_000_000_000))
    if nanosec >= 1_000_000_000:
        sec += 1
        nanosec -= 1_000_000_000
    return Duration(sec=sec, nanosec=nanosec)


def build_goal(payload: dict):
    from control_msgs.action import FollowJointTrajectory
    from trajectory_msgs.msg import JointTrajectoryPoint

    validate_joint_goal(payload)
    goal = FollowJointTrajectory.Goal()
    goal.trajectory.joint_names = list(payload['joint_names'])
    for src in payload['points']:
        p = JointTrajectoryPoint()
        p.positions = [float(q) for q in src['positions_rad']]
        p.time_from_start = duration_from_seconds(float(src['time_from_start_s']))
        goal.trajectory.points.append(p)
    return goal


def main():
    parser = argparse.ArgumentParser(description='Preview ROS 2 goal message without sending it')
    parser.add_argument('input', help='Previously planned joint points stored in JSON')
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding='utf-8'))
    try:
        goal = build_goal(data)
    except ImportError as err:
        print('ROS 2 message packages are unavailable. Run in Ubuntu after sourcing ROS 2 Jazzy.', file=sys.stderr)
        raise SystemExit(2) from err
    print('PASS: FollowJointTrajectory.Goal constructed in memory.')
    print('Joint names:', ', '.join(goal.trajectory.joint_names))
    print('Points:', len(goal.trajectory.points))
    t=goal.trajectory.points[-1].time_from_start
    print('Last time_from_start: %.9f s' % (t.sec + t.nanosec/1e9))
    print('IMPORTANT: NO action was sent; NO robot or controller was contacted.')
    print('This message may still be unsafe or invalid for execution; it has not been planned or collision-checked.')

if __name__ == '__main__':
    main()
