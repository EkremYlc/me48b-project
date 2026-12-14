#!/usr/bin/env python3
"""Run: python3 me48b_navigation/test/test_level.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "scripts"))
from level import angle, up  # noqa: E402


def mul(a, b):
    (x, y, z, w), (p, q, r, s) = a, b
    return w * p + x * s + y * r - z * q, w * q - x * r + y * s + z * p, w * r + x * q - y * p + z * s, w * s - x * p - y * q - z * r


def turn(axis, degrees):
    s = math.sin(math.radians(degrees) / 2)
    return tuple(s * a for a in axis) + (math.cos(math.radians(degrees) / 2),)


mounted = mul(turn((0, 1, 0), -90), turn((0, 0, 1), 180))       # an IMU can be mounted any way
start = up(*mounted)
for yaw in 0, 50, 170, -120:        # turning on the spot is not leaning
    assert angle(up(*mul(turn((0, 0, 1), yaw), mounted)), start) < 1e-4
    for pitch in 1, 5, -8:
        assert abs(angle(up(*mul(mul(turn((0, 0, 1), yaw), turn((0, 1, 0), pitch)), mounted)), start) - abs(pitch)) < 1e-4
print("OK")
