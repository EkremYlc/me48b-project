#!/usr/bin/env python3
"""Run: python3 me48b_mission/test/test_back_up.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "scripts"))
from back_up import room_behind, stuck  # noqa: E402

R, ORIGIN = 0.05, (-3.0, -3.0)


def grid(*points):
    g = np.zeros((120, 120), int)
    for x, y in points:
        g[int((y + 3) / R), int((x + 3) / R)] = 100
    return g


free = (0.0, 0.0, 0.0)
assert not stuck(grid(), R, ORIGIN, free)
assert room_behind(grid(), R, ORIGIN, free, 0.4)
assert stuck(grid((0.55, 0.38)), R, ORIGIN, free)               # right at the front left corner
assert stuck(grid((0.68, 0.0)), R, ORIGIN, free)                # 0.18 m ahead, as in D-25
assert not stuck(grid((0.85, 0.0)), R, ORIGIN, free)
assert room_behind(grid((0.55, 0.38)), R, ORIGIN, free, 0.4)
assert not room_behind(grid((-0.8, 0.0)), R, ORIGIN, free, 0.4)
assert room_behind(grid((-1.2, 0.0)), R, ORIGIN, free, 0.4)     # far enough
assert not room_behind(grid((0.0, -0.8)), R, ORIGIN, (0, 0, math.pi / 2), 0.4)     # turned: behind is -y
assert room_behind(grid((-0.8, 0.0)), R, ORIGIN, (0, 0, math.pi / 2), 0.4)
unknown = grid()
unknown[58:62, 40:46] = -1
assert not room_behind(unknown, R, ORIGIN, free, 0.4)           # unknown is not free
# ahead (negative distance)
assert room_behind(grid((-0.8, 0.0)), R, ORIGIN, free, -0.4) and not room_behind(grid((0.8, 0.0)), R, ORIGIN, free, -0.4)
# a SLAM map (walls 100, but anything above 50 counts as a wall there)
assert not room_behind(grid() + 60 * (np.arange(120)[None, :] < 50), R, ORIGIN, free, 0.4, wall=51)
print("OK")
