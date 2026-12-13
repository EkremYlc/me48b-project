#!/usr/bin/env python3
"""Run with: python3 me48b_mission/test/test_tour_route.py   (needs PyYAML, no ROS)"""
import math
import os
import sys
import unittest

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import tour_route  # noqa: E402
from victim_placement import place  # noqa: E402


class Tour(unittest.TestCase):
    def test_way_through_for_every_seed(self):
        with open(os.path.join(HERE, "..", "config", "victim_areas_test_tunnel.yaml")) as f:
            config = yaml.safe_load(f)
        goal = config["tour_goal"]["x"], config["tour_goal"]["y"]
        blocked = []
        for seed in range(60):
            victims = [(x, y, person) for x, y, _, _, person in place(3, config, seed)]
            try:
                path = tour_route.plan((0.0, 0.0), goal, config, victims)
                turn = tour_route.plan((0.0, 0.0), goal, config, victims, turn=True)[-1]
                self.assertFalse(tour_route._blocked(*turn, config, victims, tour_route.TURN_MARGIN))
            except ValueError:
                blocked.append(seed)
                continue
            self.assertLess(math.hypot(path[-1][0] - goal[0], path[-1][1] - goal[1]), 1.6)
            for (ax, ay), (bx, by) in zip(path, path[1:]):
                self.assertLess(math.hypot(bx - ax, by - ay), 0.15)
                self.assertFalse(tour_route._blocked(bx, by, config, victims))
        print("seeds without a way through:", blocked)
        self.assertEqual(blocked, [])


if __name__ == "__main__":
    unittest.main()
