#!/usr/bin/env python3
"""Explores the mine without Gazebo (perfect LiDAR and driving, the tools of test_view_planner.py) with five people at random places,
with and without the check of the walls at the end, and counts the people whose tag box was never in the picture:
    python3 docs/experiments/duvar_benzetim.py FIRST_SEED NUMBER [WORLD]"""
import math, os, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("scripts", "test"): sys.path.insert(0, HERE + "/../../me48b_mission/" + d)
import test_view_planner as sim, view_planner as vp
from victim_placement import load_config, place
CONFIG = HERE + "/../../me48b_mission/config/victim_areas_%s.yaml"


def world(name, seed):
    """Occupancy grid with the crates and people in it, and the places of the boxes."""
    c = load_config(CONFIG % name); f = c["floor"]; h = f["heights"]
    k, m = 2, 20      # 0.1 m to 0.05 m, and a margin
    grid = np.pad(np.where(np.isnan(h), 100, 0).repeat(k, 0).repeat(k, 1), m, constant_values=100)
    origin = f["origin"][0] - m * sim.R, f["origin"][1] - m * sim.R
    y, x = np.mgrid[0:grid.shape[0], 0:grid.shape[1]] * sim.R + sim.R / 2; x += origin[0]; y += origin[1]
    boxes = []
    for p in place(5, c, seed):
        a, b = x - p[0], y - p[1]; co, si = math.cos(p[4]), math.sin(p[4]); u, v = a * co + b * si, -a * si + b * co
        grid[(np.abs(u) < .18) & (np.abs(v) < .18)] = 100                                   # crate
        grid[(u > -.95) & (u < -.35) & (v > -.25) & (v < .2)] = 100                           # upper body, seen by the LiDAR
        boxes.append((p[0], p[1]))
    return grid, origin, boxes


def run(job):
    name, seed, walls = job
    true, origin, boxes = world(name, seed)
    sim.ORIGIN = origin
    in_picture, look, old = np.zeros(len(boxes), int), vp.ViewPlanner.look, vp.ViewPlanner.next_wall_goal
    def watch(self, pose):
        look(self, pose)
        for n, (x, y) in enumerate(boxes):
            d, b = math.hypot(x - pose[0], y - pose[1]), math.atan2(y - pose[1], x - pose[0])
            if 1.8 < d < 5 and abs((b - pose[2] + math.pi) % (2 * math.pi) - math.pi) < math.radians(26):
                s = np.arange(0, d - .35, .04)
                in_picture[n] += not (true[((pose[1] + s * math.sin(b) - origin[1]) / sim.R).astype(int), ((pose[0] + s * math.cos(b) - origin[0]) / sim.R).astype(int)] > 50).any()
    vp.ViewPlanner.look = watch
    if not walls: vp.ViewPlanner.next_wall_goal = lambda *a: None
    out = sys.stdout; sys.stdout = open(os.devnull, "w")
    try: planner, part, goals, track = sim.explore(name, true=true)
    finally: sys.stdout = out; vp.ViewPlanner.look, vp.ViewPlanner.next_wall_goal = look, old
    way = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(track, track[1:]))
    return walls, seed, [b for b, n in zip(boxes, in_picture) if n < 1], part, goals, way


if __name__ == "__main__":
    first, n = int(sys.argv[1]), int(sys.argv[2]); name = sys.argv[3] if len(sys.argv) > 3 else "mine"
    with ProcessPoolExecutor(3) as pool: R = list(pool.map(run, [(name, s, w) for s in range(first, first + n) for w in (False, True)]))
    for w in (False, True):
        q = [r for r in R if r[0] == w]
        print("%s: missed %d of %d, way %.0f m (most %.0f), goals %.0f (most %d), floor %.1f %%  %s" % ("with the walls" if w else "floor only", sum(len(r[2]) for r in q), 5 * len(q),
              np.mean([r[5] for r in q]), max(r[5] for r in q), np.mean([r[4] for r in q]), max(r[4] for r in q), 100 * np.mean([r[3] for r in q]), ["%d:(%.1f,%.1f)" % (r[1], *b) for r in q for b in r[2]]))
