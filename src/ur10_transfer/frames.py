"""Pure Python coordinate transformations with explicit frame conventions.

This module is a *reference implementation*. The thesis reports a world-to-base
rotation/translation and a 0.220 m screwdriver TCP. It is not the author's
original ur10_postprocessor.py and it does not command a robot.
"""
from __future__ import annotations

import math
from typing import Sequence


def _xyz(v: Sequence[float]) -> tuple[float, float, float]:
    if len(v) != 3:
        raise ValueError("Expected a 3-D vector")
    out = tuple(float(x) for x in v)
    if not all(math.isfinite(x) for x in out):
        raise ValueError("Coordinates must be finite")
    return out


def world_to_base(point_world: Sequence[float], base_position_world: Sequence[float], base_yaw_rad: float) -> tuple[float, float, float]:
    """p_B = R_z(yaw).T @ (p_W - base_origin_W)."""
    px, py, pz = _xyz(point_world)
    bx, by, bz = _xyz(base_position_world)
    if not math.isfinite(base_yaw_rad):
        raise ValueError("Yaw must be finite")
    dx, dy, dz = px - bx, py - by, pz - bz
    c, s = math.cos(base_yaw_rad), math.sin(base_yaw_rad)
    return (c * dx + s * dy, -s * dx + c * dy, dz)


def base_to_world(point_base: Sequence[float], base_position_world: Sequence[float], base_yaw_rad: float) -> tuple[float, float, float]:
    """p_W = base_origin_W + R_z(yaw) @ p_B."""
    x, y, z = _xyz(point_base)
    bx, by, bz = _xyz(base_position_world)
    if not math.isfinite(base_yaw_rad):
        raise ValueError("Yaw must be finite")
    c, s = math.cos(base_yaw_rad), math.sin(base_yaw_rad)
    return (bx + c*x - s*y, by + s*x + c*y, bz + z)


def downward_tool_flange_from_tip(tip_world: Sequence[float], tcp_length_m: float) -> tuple[float, float, float]:
    """Illustrative strictly vertical-down tool: flange z = tip z + length.

    This is valid ONLY under the declared downward tool orientation. For an
    arbitrarily rotated tool, replace it with a full rigid-body transform.
    """
    x, y, z = _xyz(tip_world)
    if not (math.isfinite(tcp_length_m) and tcp_length_m >= 0):
        raise ValueError("TCP length must be finite and nonnegative")
    return (x, y, z + tcp_length_m)
