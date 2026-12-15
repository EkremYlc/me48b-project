"""Which laser hits are a slope that the robot can drive on, and not a wall? No ROS in here (test/test_slope.py).

A level beam hits a ramp like a wall (docs/experiments, D-40). Three beams above each other tell them apart: on a wall all
three distances are equal, on a slope they grow evenly with the height (a plane is a straight line when cut vertically), and
on a leg or a box one of them does not fit. A slope must also be wide, so that a sitting person never becomes one.
Geometry only: a height difference h on a slope of angle a takes h / tan(a) m.
"""
import math

import numpy as np

LOW, MIDDLE, MAIN = 0.17, 0.30, 0.44    # m above the floor (me48b_extras.urdf.xacro, K-010)
STEEPEST = 20.0     # degrees; the Husky drove up 15 (D-40)
WIDTH = 0.8         # m that a slope must be wide; sitting people are ~0.5 m
TOLERANCE = 0.2     # m plus 10 % of the distance between the lowest and the highest hit
STEP = (MIDDLE - LOW) / math.tan(math.radians(STEEPEST))    # m between the lowest and the middle hit on the steepest slope
REACH = 8.0         # m; further away the two bumper lasers see nothing, so nothing can be checked
IGNORED = 1000.0    # range of a hit that is left out: neither an obstacle nor free (gmapping and costmap_2d skip it)


def nearest(points, origin, yaw, angles):
    """Distance of the point in the direction of every beam; inf where there is none. points: (n, 2), robot frame."""
    d = points - np.asarray(origin)
    distance, angle = np.hypot(*d.T), (np.arctan2(d[:, 1], d[:, 0]) - yaw + np.pi) % (2 * np.pi) - np.pi
    out = np.full(len(angles), np.inf)
    if len(points):
        order = np.argsort(angle)
        k = np.clip(np.searchsorted(angle[order], angles), 1, max(len(order) - 1, 1))
        left, right = order[k - 1], order[np.minimum(k, len(order) - 1)]
        best = np.where(np.abs(angle[left] - angles) < np.abs(angle[right] - angles), left, right)
        ok = np.abs(angle[best] - angles) < math.radians(1.5)
        out[ok] = distance[best[ok]]
    return out


def slope_beams(low, middle, main, angles):
    """True for every beam of the bumper lasers whose three hits lie on a slope. Ranges in m from the same point, inf = no hit."""
    with np.errstate(invalid="ignore"):
        step = middle - low
        expected = low + step * (MAIN - LOW) / (MIDDLE - LOW)
        on = (step > STEP) & (np.abs(main - expected) < TOLERANCE + 0.1 * (expected - low))
    on &= np.isfinite(low) & np.isfinite(middle) & np.isfinite(main)
    xy = np.column_stack([np.where(on, low, 0) * np.cos(angles), np.where(on, low, 0) * np.sin(angles)])
    good, group = np.zeros(len(on), bool), []
    for i in list(np.nonzero(on)[0]) + [None]:      # neighbours belong together; a few missing beams do not matter
        if group and (i is None or i - group[-1] > 4 or np.hypot(*(xy[i] - xy[group[-1]])) > 0.5):
            if np.hypot(*(xy[group[-1]] - xy[group[0]])) > WIDTH:
                good[group] = True
            group = []
        group.append(i)
    if good.sum() >= 8:     # beside a wall the upper beams end at the wall: take what lies on the same straight line too
        p = xy[good]
        normal = np.linalg.svd(p - p.mean(0), full_matrices=False)[2][1]
        if np.sqrt(np.mean(((p - p.mean(0)) @ normal) ** 2)) < 0.1:
            hit = np.isfinite(low)
            q = np.column_stack([np.where(hit, low, 0) * np.cos(angles), np.where(hit, low, 0) * np.sin(angles)])
            good |= hit & (np.abs((q - p.mean(0)) @ normal) < 0.1) & ~(step < 0.2)
    return good


def filter_scans(pairs, main_points, side=3.0):
    """pairs: (origin, yaw, angles, low, middle, high) of the front and the rear bumper; high = None: take the main LiDAR (it does
    not look straight back). main_points: (n, 2), nan = no hit. All in the robot frame.
    Returns the slope beams of every pair, which main hits to leave out, and which of them surely lie on a slope."""
    hit = np.isfinite(main_points[:, 0])
    out, checked, slopes = np.zeros(len(main_points), bool), np.zeros(len(main_points), bool), []
    surface = np.zeros(len(main_points), bool)
    number = np.nonzero(hit)[0]
    for origin, yaw, angles, low, middle, high in pairs:
        if high is None:
            high = nearest(main_points[hit], origin, yaw, angles)
        slope = slope_beams(low, middle, high, angles)
        slopes.append(slope)
        d = main_points[number] - np.asarray(origin)
        distance, angle = np.hypot(*d.T), (np.arctan2(d[:, 1], d[:, 0]) - yaw + np.pi) % (2 * np.pi) - np.pi
        k = np.clip(np.rint((angle - angles[0]) / (angles[1] - angles[0])).astype(int), 0, len(angles) - 1)
        inside = np.abs(angle) <= angles[-1] + 0.01
        checked[number[inside]] = True
        # The map must not get a single false wall, and a few missing beams do it no harm (gmapping, D-46). So here a narrow slope
        # counts too (robot turned away: only a strip of the ramp is in view), and so does everything too far away to check.
        with np.errstate(invalid="ignore"):
            maybe = middle - low > STEP
            maybe = maybe | np.roll(maybe, 1) | np.roll(maybe, -1)
            behind = distance > np.where(np.isfinite(middle), middle, low + STEP)[k] + 0.15
        out[number[inside & ((maybe[k] & behind) | (distance > REACH))]] = True
        with np.errstate(invalid="ignore"):
            ends = low[k] + (middle[k] - low[k]) * (MAIN - LOW) / (MIDDLE - LOW)
            surface[number[inside & slope[k] & (np.abs(distance - ends) < TOLERANCE + 0.1 * (ends - low[k]))]] = True
    far = np.hypot(*np.where(hit, main_points.T, 0.0)) > side
    return slopes, out | (hit & ~checked & far), surface     # beside the robot nobody checks: keep only what is near


class Memory:
    """Where the main LiDAR has hit a slope, in a fixed frame (odom). Later hits there are left out too, also from the side of the
    robot where the bumper lasers do not look: turning next to a ramp, that put a wall into the map (D-46)."""

    def __init__(self, cell=0.15, keep=300.0):
        self.cell, self.keep, self.cells = cell, keep, {}

    def add(self, points, now):
        for c in map(tuple, np.floor(np.asarray(points) / self.cell).astype(int)):
            self.cells[c] = now
        if len(self.cells) > 50000:
            self.cells = {c: t for c, t in self.cells.items() if t > now - self.keep}

    def near(self, points, now):
        """For each point (n, 2; nan = none): is it in or next to a remembered cell?"""
        out = np.zeros(len(points), bool)
        ok = np.isfinite(points[:, 0])
        for i, (a, b) in zip(np.nonzero(ok)[0], np.floor(points[ok] / self.cell).astype(int)):
            out[i] = any(self.cells.get((a + da, b + db), -1e9) > now - self.keep for da in (-1, 0, 1) for db in (-1, 0, 1))
        return out
