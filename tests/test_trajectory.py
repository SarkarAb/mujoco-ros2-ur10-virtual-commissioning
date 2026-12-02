import json
from pathlib import Path
import pytest
from ur10_transfer.trajectory import validate_joint_goal


def _example():
    return json.loads(Path('examples/format_only_joint_goal.json').read_text())


def test_good_demo():
    assert validate_joint_goal(_example())['points']==2


def test_duplicate_timestamp_fails():
    d=_example()
    d['points'][1]['time_from_start_s']=.01
    with pytest.raises(ValueError,match='nonmonotonic'):
        validate_joint_goal(d)


def test_joint_jump_fails():
    d=_example()
    d['points'][1]['positions_rad'][0]=.8
    with pytest.raises(ValueError,match='joint jump'):
        validate_joint_goal(d)


def test_wrong_joint_order_fails():
    d=_example()
    d['joint_names']=list(reversed(d['joint_names']))
    with pytest.raises(ValueError,match='Joint names'):
        validate_joint_goal(d)
