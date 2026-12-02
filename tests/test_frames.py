import math
from ur10_transfer.frames import world_to_base, base_to_world, downward_tool_flange_from_tip


def test_transform_roundtrip():
    origin=(.55,.50,.99)
    for p in [(.7, .2, .9),(.1, -.4, 1.2),(.55,.50,.99)]:
        q=world_to_base(p, origin, -math.pi/2)
        check=base_to_world(q, origin, -math.pi/2)
        assert max(abs(a-b) for a,b in zip(p,check))<1e-12


def test_tcp_vertical_down():
    assert downward_tool_flange_from_tip((.2,.3,.4), .22) == (.2,.3,.62)
