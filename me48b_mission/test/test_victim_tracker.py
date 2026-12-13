#!/usr/bin/env python3
"""Run with: python3 me48b_mission/test/test_victim_tracker.py   (needs numpy, no ROS)"""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from victim_tracker import VictimTracker, victim_number  # noqa: E402


def camera_pose(x, y, yaw):
    """Optical frame (x right, y down, z forward) of a camera 0.57 m above the floor, looking along yaw."""
    c, s = np.cos(yaw), np.sin(yaw)
    pose = np.eye(4)
    pose[:3, :3] = np.array([[s, 0, c], [-c, 0, s], [0, -1, 0]])
    pose[:3, 3] = x, y, 0.57
    return pose


def seen_from(pose, box):
    return np.linalg.inv(pose).dot(np.append(box, 1.0))[:3]


class VictimNumber(unittest.TestCase):
    def test_boxes(self):
        self.assertEqual(victim_number([0, 1, 2, 3]), 0)
        self.assertEqual(victim_number((7, 5, 4, 6)), 1)

    def test_other_tags(self):
        for ids in ([], [0], [1, 2, 3, 4], [0, 1, 2], [0, 1, 2, 7]):
            self.assertIsNone(victim_number(ids), ids)


class Tracking(unittest.TestCase):
    def setUp(self):
        self.tracker = VictimTracker(gate=1.0, min_count=5)
        self.box = np.array([8.0, -1.1, 0.15])

    def see(self, box, pose, times=1, number=0, error=(0, 0, 0)):
        for _ in range(times):
            self.tracker.add(number, seen_from(pose, np.asarray(box) + error), pose)

    def position(self, number=0):
        return self.tracker.found()[number].position

    def test_reported_only_after_enough_measurements(self):
        self.see(self.box, camera_pose(3, 0, 0), times=4)
        self.assertEqual(self.tracker.found(), {})
        self.see(self.box, camera_pose(3, 0, 0))
        np.testing.assert_allclose(self.position(), self.box, atol=1e-9)

    def test_same_victim_from_other_places_is_counted_once(self):
        for pose in (camera_pose(3, 0, 0), camera_pose(5, 0.5, -0.5), camera_pose(11, -1, np.pi)):
            self.see(self.box, pose, times=6)
        self.assertEqual(list(self.tracker.found()), [0])
        np.testing.assert_allclose(self.position(), self.box, atol=1e-9)

    def test_close_victims_stay_apart(self):
        other = self.box + [0.4, 0, 0]
        for _ in range(6):
            self.see(self.box, camera_pose(4, 0, 0), number=0)
            self.see(other, camera_pose(4, 0, 0), number=1)
        np.testing.assert_allclose(self.position(0), self.box, atol=1e-9)
        np.testing.assert_allclose(self.position(1), other, atol=1e-9)

    def test_near_measurements_count_more(self):
        self.see(self.box, camera_pose(0, 0, 0), times=10, error=(0.4, 0, 0))     # 8 m away
        self.see(self.box, camera_pose(6, 0, 0), times=10)                        # 2 m away
        self.assertLess(np.linalg.norm(self.position() - self.box), 0.01)

    def test_behind_the_camera_and_invalid_are_dropped(self):
        pose = camera_pose(3, 0, 0)
        for bad in ((0.2, 0.1, -5.9), (0, 0, 0), (float("nan"), 0, 5)):
            for _ in range(10):
                self.assertFalse(self.tracker.add(0, bad, pose))
        self.assertEqual(self.tracker.found(), {})

    def test_outliers_first(self):
        pose = camera_pose(3, 0, 0)
        for error in ((3, 0, 0), (0, 4, 0)):
            self.see(self.box, pose, error=error)
        self.see(self.box, pose, times=6)
        np.testing.assert_allclose(self.position(), self.box, atol=1e-9)

    def test_outliers_later_do_not_move_it(self):
        pose = camera_pose(3, 0, 0)
        self.see(self.box, pose, times=6)
        for _ in range(20):
            self.see(self.box, pose, error=(5, 0, 0))
            self.see(self.box, pose)
        np.testing.assert_allclose(self.position(), self.box, atol=1e-9)

    def test_wrong_start_is_corrected(self):
        pose = camera_pose(3, 0, 0)
        self.see(self.box, pose, times=5, error=(3, 0, 0))
        self.assertGreater(np.linalg.norm(self.position() - self.box), 2)
        self.see(self.box, pose, times=5)
        np.testing.assert_allclose(self.position(), self.box, atol=1e-9)

    def test_few_far_measurements_after_drift_do_not_replace_a_good_position(self):
        """D-10, seed 1: seen well on the way out, then again from further away after 1.1 m of odometry drift."""
        self.see(self.box, camera_pose(5.5, 0, 0), times=200)
        self.see(self.box, camera_pose(4, 0, 0), times=10, error=(-0.9, 0.7, 0))
        np.testing.assert_allclose(self.position(), self.box, atol=1e-9)

    def test_noisy_drive_past(self):
        """Noise as in the Gazebo measurement (about 4 mm at 3 m, growing with the square of the distance), plus
        a quarter of the far measurements wrong by 12 m."""
        rng = np.random.default_rng(1)
        for x in np.arange(0, 6, 0.1):
            pose = camera_pose(x, 0, 0)
            distance = np.linalg.norm(seen_from(pose, self.box))
            error = rng.normal(0, 0.004 * (distance / 3) ** 2, 3)
            if distance > 5 and rng.random() < 0.25:
                error = error + [-12, 0, 0]
            self.see(self.box, pose, error=error)
        self.assertEqual(list(self.tracker.found()), [0])
        self.assertLess(np.linalg.norm(self.position() - self.box), 0.01)


if __name__ == "__main__":
    unittest.main()
