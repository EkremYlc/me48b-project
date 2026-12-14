#!/usr/bin/env python3
"""python3 me48b_mission/test/test_evaluate_runs.py"""
import math
import os
import unittest
from importlib.machinery import SourceFileLoader

import numpy as np

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "evaluate_runs")
ev = SourceFileLoader("evaluate_runs", path).load_module()


class Test(unittest.TestCase):
    def test_rest(self):
        # 10 s driving, 50 s standing with a little shaking, then on
        track = [[t, 0.1 * t, 0, 0] for t in range(11)] + [[t, 1 + 0.01 * (t % 2), 0, 0] for t in range(11, 61)] + [[61, 2, 0, 0]]
        self.assertAlmostEqual(ev.longest_rest(track), 51, delta=2)

    def test_turning_is_not_resting(self):
        self.assertLess(ev.longest_rest([[t, 0, 0, (15 * t) % 360 - 180] for t in range(100)]), 3)

    def test_match(self):
        good, wrong = ev.match({0: (1, 1.1), 1: (5, 5), 7: (0, 0)}, {0: (1, 1), 1: (9, 9), 2: (3, 3)})
        self.assertEqual((list(good), wrong), ([0], 2))
        self.assertAlmostEqual(good[0], 0.1)

    def test_person(self):
        point = np.array([[0.0, 0.0]])
        self.assertAlmostEqual(ev.closest_person([[0, 0, 0, 0]], [(1.0, 0.0, 0.0)], point), 0.5)       # ahead
        self.assertAlmostEqual(ev.closest_person([[0, 0, 0, 90]], [(1.0, 0.0, 0.0)], point), 0.665)    # beside
        self.assertEqual(ev.closest_person([[0, 0, 0, 0]], [(0.4, 0.2, math.pi)], point), 0)


if __name__ == "__main__":
    unittest.main()
