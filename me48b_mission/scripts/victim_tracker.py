"""Turns many position measurements of the victim boxes into one position per victim. No ROS in here, so it can be
tested on any computer (test/test_victim_tracker.py). Used by the victim_localizer node.

The method and its numbers: docs/kazazede_tespiti.md, section 4, and docs/decisions.md, K-021.
"""
from collections import deque

import numpy as np

TAGS_PER_BOX = 4


def victim_number(tag_ids):
    """Victim whose box carries these tags (victim N has 4N .. 4N+3), or None if it is not one of our boxes."""
    ids = sorted(tag_ids)
    first = ids[0] if ids else -1
    if first < 0 or first % TAGS_PER_BOX or ids != list(range(first, first + TAGS_PER_BOX)):
        return None
    return first // TAGS_PER_BOX


class Victim:
    """Position of one victim: the average of its measurements, weighted by 1/variance.

    Weighted average: Siegwart, Introduction to Autonomous Mobile Robots, 5.6.3.1, eq. 5.33-5.34. The variance
    grows with the 4th power of the distance (arXiv 2404.13767, section IV-C); its scale cancels out.

    A measurement further than `gate` from the estimate is not averaged in, but kept aside. If `min_count` of those
    agree with each other, nothing has matched the estimate since, and together they weigh at least as much as the
    estimate, the estimate is the wrong one, and the victim starts again from them. Without the weight, a few far
    measurements after odometry drift replaced a good estimate (docs/experiments, D-10). The first estimate is made
    the same way.
    """

    def __init__(self, gate, min_count):
        self.gate = gate
        self.min_count = min_count
        self.position = None
        self.count = 0
        self.closest = float("inf")     # m, distance of the nearest measurement used
        self._weight = 0.0
        self._aside = deque(maxlen=40 * min_count)

    def add(self, position, distance):
        """Returns True if the estimate changed."""
        position = np.asarray(position, dtype=float)
        if self.position is not None and np.linalg.norm(position - self.position) <= self.gate:
            self._aside.clear()
            self._average(position, distance)
            return True
        self._aside.append((position, distance))
        return self._start()

    def _average(self, position, distance):
        weight = distance ** -4.0
        if self.position is None:
            self.position = np.zeros(3)
        self._weight += weight
        self.position = self.position + (position - self.position) * weight / self._weight
        self.count += 1
        self.closest = min(self.closest, distance)

    def _start(self):
        """Starts from the measurements near the median, if there are enough and they are the majority."""
        if len(self._aside) < self.min_count:
            return False
        median = np.median([p for p, _ in self._aside], axis=0)
        agreeing = [(p, d) for p, d in self._aside if np.linalg.norm(p - median) <= self.gate]
        if len(agreeing) < self.min_count or 2 * len(agreeing) <= len(self._aside):
            return False
        if sum(d ** -4.0 for _, d in agreeing) < self._weight * (1 - 1e-9):
            return False
        self.position, self._weight, self.count, self.closest = None, 0.0, 0, float("inf")
        for p, d in agreeing:
            self._average(p, d)
        self._aside.clear()
        return True


class VictimTracker:
    """All victims seen so far. A box that is seen again updates its victim; it never adds a second one."""

    def __init__(self, gate=1.0, min_count=5):
        self.gate = gate
        self.min_count = min_count
        self._victims = {}

    def add(self, number, position_in_camera, camera_to_target):
        """Adds one measurement; returns True if a victim's estimate changed.

        position_in_camera: box center in the optical frame (z forward), m.
        camera_to_target: 4x4 transform from that frame to the frame in which the victims are reported.
        """
        position = np.asarray(position_in_camera, dtype=float)
        if not np.all(np.isfinite(position)) or position[2] <= 0:
            return False        # behind the camera: impossible, a wrong solution of the pose estimation
        in_target = np.asarray(camera_to_target).dot(np.append(position, 1.0))[:3]
        victim = self._victims.setdefault(number, Victim(self.gate, self.min_count))
        return victim.add(in_target, float(np.linalg.norm(position)))

    def found(self):
        """{victim number: Victim} for the victims with enough measurements to be reported."""
        return {n: v for n, v in sorted(self._victims.items()) if v.position is not None}
