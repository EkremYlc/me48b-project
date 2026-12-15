#!/usr/bin/env python3
"""Run: python3 me48b_navigation/test/test_slope.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "scripts"))
from slope import LOW, MAIN, MIDDLE, filter_scans  # noqa: E402

rng = np.random.default_rng(1)
ANGLES, MAIN_ANGLES = np.linspace(-1.5, 1.5, 181), np.radians(np.linspace(-135, 135, 720))
FRONT, REAR, MAIN_AT = (0.5, 0.0), (-0.5, 0.0), (0.22, 0.0)


def scan(origin, yaw, angles, height, limit, ramps=(), boxes=(), half=1.5, end=12.0, back=-2.0, noise=0.005, pitch=0.0):
    """Tunnel along x with walls at y = +-half, x = end and x = back. ramps: (foot, degrees, +1 up away from the robot or -1),
    boxes: (x0, x1, y0, y1, top). pitch: radians, nose up; the beams then rise."""
    out = np.full(len(angles), np.inf)
    for i, a in enumerate(angles + yaw):
        c, s = math.cos(a), math.sin(a)
        rise, d = c * math.tan(pitch), []
        if abs(s) > 1e-9: d.append((math.copysign(half, s) - origin[1]) / s)
        if abs(c) > 1e-9: d.append(((end if c > 0 else back) - origin[0]) / c)
        for foot, degrees, sign in ramps:       # height of the floor = tan * (x - foot) * sign, above 0 only
            t = math.tan(math.radians(degrees)) * sign
            if abs(c * t - rise) > 1e-9:
                r = (height - t * (origin[0] - foot)) / (c * t - rise)
                if r > 0 and (origin[0] + r * c - foot) * sign > 0: d.append(r)
        if rise < 0: d.append(-height / rise)   # nose down: the flat floor
        for x0, x1, y0, y1, top in boxes:
            if height > top: continue
            t0, t1 = -np.inf, np.inf
            for o, v, lo, hi in ((origin[0], c, x0, x1), (origin[1], s, y0, y1)):
                if abs(v) < 1e-9:
                    if not lo <= o <= hi: t0 = np.inf
                else: t0, t1 = max(t0, min((lo - o) / v, (hi - o) / v)), min(t1, max((lo - o) / v, (hi - o) / v))
            if 0 < t0 <= t1: d.append(t0)
        r = min([x for x in d if x > 0] + [np.inf])
        if r < limit: out[i] = r + rng.normal(0, noise)
    return out


def look(**world):
    pairs = [(o, y, ANGLES, scan(o, y, ANGLES, LOW, 10, **world), scan(o, y, ANGLES, MIDDLE, 10, **world),
              None if o is FRONT else scan(o, y, ANGLES, MAIN, 10, **world)) for o, y in ((FRONT, 0.0), (REAR, math.pi))]
    r = scan(MAIN_AT, 0.0, MAIN_ANGLES, MAIN, 30, **dict(world, noise=0.012))
    pts = np.column_stack([MAIN_AT[0] + r * np.cos(MAIN_ANGLES), MAIN_AT[1] + r * np.sin(MAIN_ANGLES)])
    pts[~np.isfinite(r)] = np.nan
    slopes, out, _ = filter_scans(pairs, pts)
    with np.errstate(invalid="ignore"):
        low = [np.column_stack([o[0] + p[3] * np.cos(ANGLES + y), o[1] + p[3] * np.sin(ANGLES + y)]) for p, (o, y) in zip(pairs, ((FRONT, 0.0), (REAR, math.pi)))]
    return slopes, out, pts, low


# a tunnel without slopes: nothing is left out except what is too far away
slopes, out, pts, low = look(end=8.0)
assert not slopes[0].any() and not slopes[1].any() and out.sum() == 0
# ramps in front: no wall may remain where the ramp is, the side walls stay
for degrees in 5, 10, 15:
    for foot in 0.8, 1.5, 3.0, 5.0:
        slopes, out, pts, low = look(ramps=[(foot, degrees, 1)], end=40.0)
        kept, foot_low = pts[~out & np.isfinite(pts[:, 0])], low[0][~slopes[0] & np.isfinite(low[0][:, 0])]
        false = (np.abs(kept[:, 1]) < 1.2) & (kept[:, 0] > foot)
        assert not false.any(), (degrees, foot, kept[false])
        false = (np.abs(foot_low[:, 1]) < 0.7) & (foot_low[:, 0] > foot)
        assert foot > 4 or not false.any(), (degrees, foot, foot_low[false])
        assert (np.abs(np.abs(kept[:, 1]) - 1.5) < 0.1).sum() > 150
# the same ramp behind the robot
slopes, out, pts, low = look(ramps=[(-1.0, 10, -1)], back=-30.0)
kept = pts[~out & np.isfinite(pts[:, 0])]
assert slopes[1].any() and not ((np.abs(kept[:, 1]) < 1.2) & (kept[:, 0] < -1.5)).any()
# on a ramp with the nose down: the flat floor ahead is not a wall either
slopes, out, pts, low = look(pitch=math.radians(-10), end=40.0)
kept = pts[~out & np.isfinite(pts[:, 0])]
assert not ((np.abs(kept[:, 1]) < 1.2) & (kept[:, 0] > 1)).any()
# steep rubble (40 degrees), low boxes and a sitting person (legs, knees, body) stay obstacles, alone and in front of a ramp
for world in (dict(ramps=[(2.0, 40, 1)]), dict(boxes=[(2, 2.4, -1.5, 1.5, 0.25)]), dict(boxes=[(2, 2.4, -1.5, 1.5, 0.35)]),
              dict(boxes=[(2.0, 2.4, -0.25, 0.25, 0.2), (2.4, 2.8, -0.25, 0.25, 0.35), (2.8, 3.1, -0.25, 0.25, 0.9)]),
              dict(boxes=[(1.6, 2.0, -0.25, 0.25, 0.2), (2.0, 2.4, -0.25, 0.25, 0.9)], ramps=[(3.0, 10, 1)])):
    slopes, out, pts, low = look(**dict(dict(end=8.0), **world))
    near = (np.abs(low[0][:, 1]) < 0.25) & (low[0][:, 0] < 2.6)
    assert near.sum() > 5 and not slopes[0][near].any(), world
# the memory: a slope seen once stays a slope
from slope import Memory  # noqa: E402
m = Memory()
m.add(np.array([[5.0, 0.0], [5.1, 0.3]]), 10.0)
assert m.near(np.array([[5.05, 0.1], [7.0, 0.0], [np.nan, np.nan]]), 20.0).tolist() == [True, False, False]
assert not m.near(np.array([[5.05, 0.1]]), 400.0).any()        # forgotten after 300 s
print("OK")
