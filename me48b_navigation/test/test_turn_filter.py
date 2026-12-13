#!/usr/bin/env python3
"""Run with: python3 me48b_navigation/test/test_turn_filter.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from turn_filter import limit  # noqa: E402


class Limit(unittest.TestCase):
    def test_straight_and_small_corrections_unchanged(self):
        for turn in (0.0, 0.1, -0.1):
            self.assertEqual(limit(0.4, turn), (0.4, turn))

    def test_fast_turns_on_the_spot(self):
        for turn in (0.3, -0.3, 0.6):
            self.assertEqual(limit(0.4, turn), (0.0, turn))

    def test_in_between_slower(self):
        forward, turn = limit(0.4, -0.2)
        self.assertAlmostEqual(forward, 0.2)
        self.assertEqual(turn, -0.2)


if __name__ == "__main__":
    unittest.main()
