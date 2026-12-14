#!/usr/bin/env python3
"""Run: python3 me48b_mission/test/test_view_planner.py [picture.ppm]

Explores the two test worlds without Gazebo: a perfect LiDAR (270 degrees, 15 m) uncovers the map, the robot moves along
the shortest way and turns at the end. Checks that it ends, sees nearly everything, and gets over places it can not reach.
"""
import math
import os
import sys
import time

import numpy as np
import yaml

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import view_planner as vp  # noqa: E402

R = 0.05
ORIGIN = (-20.0, -20.0)


def world(name):
    with open(os.path.join(HERE, "..", "config", "victim_areas_%s.yaml" % name)) as f:
        c = yaml.safe_load(f)
    grid = np.full((800, 800), 100)
    y, x = np.mgrid[0:800, 0:800] * R + R / 2 - 20.0
    for a in c["areas"] + c["passages"]:
        grid[(x > a["x"][0]) & (x < a["x"][1]) & (y > a["y"][0]) & (y < a["y"][1])] = 0
    for o in c["obstacles"]:
        grid[np.hypot(x - o["x"], y - o["y"]) < o["radius"]] = 100
    return grid


def scan(true, known, pose):
    """What the LiDAR sees from here goes into the known map."""
    for a in np.radians(np.arange(-135, 135, 0.375)) + pose[2]:
        s = np.arange(0, 15, R / 2)
        i = ((pose[1] + s * math.sin(a) - ORIGIN[1]) / R).astype(int).clip(0, true.shape[0] - 1)
        j = ((pose[0] + s * math.cos(a) - ORIGIN[0]) / R).astype(int).clip(0, true.shape[1] - 1)
        hit = np.argmax(true[i, j] > 50) if (true[i, j] > 50).any() else len(s) - 1
        known[i[:hit], j[:hit]] = 0
        if true[i[hit], j[hit]] > 50:
            known[i[hit], j[hit]] = 100


def way_to(planner, pose, goal):
    """Cells of the shortest way, from the robot to the goal."""
    passable = (planner.cells == vp.FREE) & ~vp.near(planner.cells == vp.WALL, vp.DRIVE_CLEARANCE)
    d = vp.distances(passable, planner.index(goal[0], goal[1]))
    at, path = planner.index(pose[0], pose[1]), []
    while d[at] > 0 and len(path) < 2000:
        at = min(((at[0] + a, at[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b), key=lambda p: d[p])
        path.append(planner.position(*at))
    return path


def explore(name, blocked=None, true=None):
    true = world(name) if true is None else true
    known, planner = np.full(true.shape, -1), vp.ViewPlanner()
    pose, driven, goals, track, slowest = (0.0, 0.0, 0.0), 0.0, 0, [(0.0, 0.0)], 0.0
    scan(true, known, pose)
    planner.set_map(known, R, ORIGIN)
    planner.look(pose)
    while goals < 200:
        t = time.time()
        goal = planner.next_goal(pose)
        slowest = max(slowest, time.time() - t)
        if goal is None:
            if planner.forget_failures() and goals < 100:
                blocked = None
                continue
            break
        goals += 1
        if blocked and math.hypot(goal[0] - blocked[0], goal[1] - blocked[1]) < blocked[2]:
            planner.gave_up()
            continue
        for k, (x, y) in enumerate(way_to(planner, pose, goal)):
            if math.hypot(x - pose[0], y - pose[1]) > 0:
                pose = x, y, math.atan2(y - pose[1], x - pose[0])
            driven += math.hypot(x - track[-1][0], y - track[-1][1])
            track.append((x, y))
            planner.look(pose)
            if k % 10 == 9:
                scan(true, known, pose)
                planner.set_map(known, R, ORIGIN)
                if not planner.still_good():
                    break
        else:
            pose = pose[0], pose[1], goal[2]
            planner.look(pose)
            scan(true, known, pose)
            planner.set_map(known, R, ORIGIN)
            planner.arrived()
    floor = vp.shrink(true, R) == vp.FREE
    part = (planner.seen & floor).sum() / floor.sum()
    print("%s: %d goals, %.0f m, camera saw %.0f %% of the floor, slowest choice %.2f s" % (name, goals, driven, 100 * part, slowest))
    return planner, part, goals, track


if __name__ == "__main__":
    for n in ("test_tunnel", "test_cave"):
        planner, part, goals, track = explore(n)
        assert part > 0.93 and goals < 60
        if len(sys.argv) > 1:
            image = np.full(planner.cells.shape + (3,), 200, np.uint8)
            image[planner.cells == vp.FREE] = (255, 200, 200)
            image[planner.seen & (planner.cells == vp.FREE)] = (200, 240, 200)
            image[planner.cells == vp.WALL] = 0
            for x, y in track:
                image[planner.index(x, y)] = (0, 0, 255)
            with open(sys.argv[1].replace(".ppm", "_%s.ppm" % n), "wb") as f:
                f.write(b"P6 %d %d 255\n" % image.shape[1::-1] + image[::-1].tobytes())
    # legs the map does not show: no goal without room to turn beside them, and a chosen goal is dropped when they appear
    planner = vp.ViewPlanner()
    known = np.full((800, 800), -1)
    scan(world("test_tunnel"), known, (0.0, 0.0, 0.0))
    planner.set_map(known, R, ORIGIN)
    goal = planner.next_goal((0.0, 0.0, 0.0))
    window = (goal[0] - 3, goal[1] - 3, goal[0] + 3, goal[1] + 3)
    planner.set_low(np.array([[goal[0] + 0.4, goal[1]]]), window)
    assert not planner.still_good()
    other = planner.next_goal((0.0, 0.0, 0.0))
    assert math.hypot(other[0] - goal[0] - 0.4, other[1] - goal[1]) > vp.TURN_CLEARANCE and planner.still_good()
    planner.set_low(np.zeros((0, 2)), window)       # gone again
    assert not len(planner.low)
    # the second leg can not be reached at first (the robot is stuck): it must come back to it
    _, part, _, _ = explore("test_tunnel", blocked=(10.5, 6.0, 5.0))
    assert part > 0.93
    print("OK")
