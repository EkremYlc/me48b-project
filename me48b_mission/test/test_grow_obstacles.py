#!/usr/bin/env python3
"""Run: python3 me48b_mission/test/test_grow_obstacles.py"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "scripts"))
from grow_obstacles import grow_obstacles  # noqa: E402

g = np.full((60, 80), -1)
g[20:40, 20:60] = 0
g[30, 40] = 100
out = grow_obstacles(g, 5)
assert out[30, 45] == 100 and out[30, 46] == 0 and out[25, 40] == 100 and out[34, 44] == 0
assert ((out == -1) == (g == -1)).all()         # unknown stays unknown: that is what the explorer looks for
assert g[30, 41] == 0                           # the map itself is not changed

g = np.zeros((40, 40), int)
g[:, 10] = g[:, 18] = 100                       # a gap of 7 free cells (0.35 m)
assert (grow_obstacles(g, 8)[:, 10:19] == 100).all()
assert (grow_obstacles(np.full((10, 10), -1), 8) == -1).all()
print("OK")
