#!/usr/bin/env python3
"""Run: python3 me48b_navigation/test/test_leg_margin.py"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "scripts"))
from leg_margin import grow, low_only  # noqa: E402

angles = np.linspace(-1.5, 1.5, 181)
# the main LiDAR (1 degree apart, at the origin) sees a wall 3 m away all around
main = np.full(271, 3.0)
points = np.array([[1.0, 0.0], [2.95, 0.0], [0.0, 1.0], [-1.0, 0.0]])       # leg, wall, leg at the side, behind it
assert low_only(points, main, np.radians(-135), np.radians(1), (0, 0, 0, 1)).tolist() == [True, False, True, False]
# a wall 1 m away on the left only (angles > 0), then the same readings from a LiDAR that is mounted upside down
main = np.where(np.radians(np.arange(-135, 136)) > 0, 1.0, 3.0)
points = np.array([[0.0, 1.0], [0.0, -1.0]])        # left, right
assert low_only(points, main, np.radians(-135), np.radians(1), (0, 0, 0, 1)).tolist() == [False, True]
assert low_only(points, main, np.radians(-135), np.radians(1), (0, 0, 0, -1)).tolist() == [True, False]

ranges = np.full(181, np.inf)
ranges[90] = 1.0        # straight ahead
out = grow(ranges, angles, np.isfinite(ranges), 0.15)
assert abs(out[90] - 0.85) < 1e-6
wide = angles[np.isfinite(out)]
assert abs(np.sin(wide.max()) - 0.15) < 0.02 and abs(np.sin(wide.min()) + 0.15) < 0.02
assert np.array_equal(grow(ranges, angles, np.zeros(181, bool), 0.15), ranges)      # walls are left alone
ranges[90] = 0.1        # closer than the margin: still a valid range
assert grow(ranges, angles, np.isfinite(ranges), 0.15).min() >= 0.06
print("OK")
