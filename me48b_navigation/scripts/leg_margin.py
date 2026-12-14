"""Makes what only the low laser sees a little bigger. No ROS in here (test/test_leg_margin.py).

The last 10 cm of a foot do not reach the costmap, so the robot drove onto one (docs/experiments, D-32 run kendi_76).
Walls stay as they are: the main LiDAR sees them too, and the tunnel must not become narrower.
"""
import numpy as np


def low_only(points, main_ranges, main_min, main_step, main_pose, gap=0.3):
    """Which points (n, 2; robot frame) does the main LiDAR look over? main_pose: its x, y, yaw in the robot frame and
    -1 if it is mounted upside down (its angles then grow clockwise; the Husky's front_laser is), else 1."""
    d = points - np.asarray(main_pose[:2])
    distance, angle = np.hypot(*d.T), main_pose[3] * (np.arctan2(d[:, 1], d[:, 0]) - main_pose[2])
    i = np.rint(((angle + np.pi) % (2 * np.pi) - np.pi - main_min) / main_step).astype(int)
    seen = (i >= 0) & (i < len(main_ranges))        # outside its field of view nobody knows: leave it as it is
    return seen & (np.asarray(main_ranges)[np.clip(i, 0, len(main_ranges) - 1)] > distance + gap)


def grow(ranges, angles, which, margin):
    """Ranges of the low laser as if every hit in `which` were a disc of radius `margin`."""
    ranges = np.asarray(ranges, float)
    out = ranges.copy()
    for k in np.nonzero(which)[0]:
        turn = angles - angles[k]
        side = ranges[k] * np.sin(turn)
        hit = (np.abs(side) < margin) & (np.abs(turn) < np.pi / 2)
        front = ranges[k] * np.cos(turn[hit]) - np.sqrt(margin ** 2 - side[hit] ** 2)
        out[hit] = np.minimum(out[hit], np.maximum(front, 0.06))        # range_min of the laser is 0.05 m
    return out
