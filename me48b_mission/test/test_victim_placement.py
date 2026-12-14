#!/usr/bin/env python3
"""Run with: python3 me48b_mission/test/test_victim_placement.py   (needs PyYAML, no ROS)"""
import math
import os
import sys
import unittest

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import victim_placement as vp  # noqa: E402


class Placement(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(HERE, "..", "config", "victim_areas_test_tunnel.yaml")) as f:
            self.config = yaml.safe_load(f)

    def test_same_seed_same_places(self):
        self.assertEqual(vp.place(4, self.config, 7), vp.place(4, self.config, 7))
        self.assertNotEqual(vp.place(4, self.config, 7), vp.place(4, self.config, 8))

    def test_places_are_allowed(self):
        half_diagonal = 0.18 * math.sqrt(2) - 0.01      # crate
        legs = set()
        for seed in range(500):
            places = vp.place(4, self.config, seed)
            self.assertEqual(len(places), 4)
            for i, (x, y, z, _, person_yaw) in enumerate(places):
                inside = [k for k, a in enumerate(self.config["areas"])
                          if a["x"][0] + half_diagonal < x < a["x"][1] - half_diagonal
                          and a["y"][0] + half_diagonal < y < a["y"][1] - half_diagonal]
                self.assertEqual(len(inside), 1, (seed, x, y))
                legs.update(inside)
                self.assertEqual(z, 0.0)
                # The person (corners measured from the mesh, in the model frame) must be inside the tunnel too.
                area = self.config["areas"][inside[0]]
                c, s = math.cos(person_yaw), math.sin(person_yaw)
                for px in (-1.13, -0.37):
                    for py in (-0.82, 0.21):
                        self.assertTrue(area["x"][0] < x + c * px - s * py < area["x"][1], (seed, x, y))
                        self.assertTrue(area["y"][0] < y + s * px + c * py < area["y"][1], (seed, x, y))
                self.assertGreaterEqual(math.hypot(x, y), vp.START_GAP)
                for o in self.config["obstacles"]:
                    self.assertGreaterEqual(math.hypot(x - o["x"], y - o["y"]), o["radius"] + vp.OBSTACLE_GAP)
                for other in places[:i]:
                    self.assertGreaterEqual(math.hypot(x - other[0], y - other[1]), vp.VICTIM_GAP)
        self.assertEqual(legs, {0, 1})

    def test_mine(self):
        """In the mine the tunnels are not straight: crate and person stand on floor, people are apart from each other."""
        config = vp.load_config(os.path.join(HERE, "..", "config", "victim_areas_mine.yaml"))
        self.assertEqual(vp.place(5, config, 3), vp.place(5, config, 3))
        for seed in range(100):
            places = vp.place(5, config, seed)
            for i, (x, y, z, _, yaw) in enumerate(places):
                self.assertAlmostEqual(z, vp.floor_height(config, x, y))
                self.assertGreaterEqual(math.hypot(x, y), vp.START_GAP)
                c, s = math.cos(yaw), math.sin(yaw)
                for px in (-1.13, 0.18):
                    for py in (-0.82, 0.21):
                        self.assertFalse(math.isnan(vp.floor_height(config, x + c * px - s * py, y + s * px + c * py)), (seed, x, y))
                for other in places[:i]:
                    self.assertGreaterEqual(math.hypot(x - other[0], y - other[1]), vp.VICTIM_GAP)

    def test_too_many(self):
        with self.assertRaises(ValueError):
            vp.place(100, self.config, 1)


if __name__ == "__main__":
    unittest.main()
