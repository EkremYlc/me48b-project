#!/usr/bin/env python3
"""Run: python3 me48b_mission/test/test_mission_report.py [folder to keep the report in]"""
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "scripts"))
import mission_report as mr  # noqa: E402

grid = np.full((200, 200), -1)          # 10 x 10 m, origin (-2, -5): a room of 6 x 3 m
grid[70:130, 30:150] = 0
grid[[70, 129], 30:150] = 100
seen = np.zeros(grid.shape, bool)
seen[:, :90] = True
path = [(0.0, 0.0), (4.0, 0.0), (0.2, 0.1)]
folder = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()
mr.save(folder, "DONE", "nothing left to explore", 123.4, grid, 0.05, (-2.0, -5.0), {3: (3.0, 1.0), 1: (4.5, -1.0)}, path, seen)
report = open(os.path.join(folder, "report.md")).read()
assert "123 s, 8 m driven" in report and "Victims found: 2" in report and report.index("| 1 |") < report.index("| 3 |")
assert "back at the entrance" in report and "50 %" in report
image = np.array(mr.Image.open(os.path.join(folder, "map.png")).convert("RGB")).astype(int)
orange = np.argwhere(np.abs(image - np.array(mr.VICTIM)).sum(axis=2) < 10)
# both victims are in the picture, the one with y = 1 above the one with y = -1
assert len(orange) > 200 and np.ptp(orange[:, 0]) > 2.0 / 0.05 * mr.SCALE * 0.9
assert mr.draw(np.full((5, 5), -1), 0.05, (0, 0), {}).size        # nothing known yet: still a picture
print("OK")
