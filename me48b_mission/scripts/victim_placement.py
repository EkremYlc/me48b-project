"""Picks random places for the victim boxes. No ROS in here, so it can be tested on any computer
(test/test_victim_placement.py). Used by the place_victims script.
"""
import math
import random

WALL_DISTANCE = (0.25, 0.45)    # m, wall to box center; a 0.30 m box turned by 45 deg reaches 0.21 m
END_MARGIN = 0.5                # m, kept free at both ends of an area
OBSTACLE_GAP = 1.0              # m, edge of an obstacle to box center: the Husky (~0.7 m wide) still fits
START_GAP = 2.0                 # m, robot start to box center
VICTIM_GAP = 2.0                # m, between two victims


def _pick(area, rng):
    wall = rng.choice(area["walls"])
    axis, end = wall.split("_")
    low, high = area[axis]
    distance = rng.uniform(*WALL_DISTANCE)
    across = low + distance if end == "min" else high - distance
    other = "y" if axis == "x" else "x"
    along = rng.uniform(area[other][0] + END_MARGIN, area[other][1] - END_MARGIN)
    return (across, along) if axis == "x" else (along, across)


def _free(x, y, places, config):
    def distance(other):
        return math.hypot(x - other[0], y - other[1])

    start = config["start"]
    return (distance((start["x"], start["y"])) >= START_GAP
            and all(distance((o["x"], o["y"])) >= o["radius"] + OBSTACLE_GAP for o in config.get("obstacles") or [])
            and all(distance(p) >= VICTIM_GAP for p in places))


def place(count, config, seed, tries=10000):
    """Returns [(x, y, z, yaw)] for `count` boxes. The same seed and config always give the same places."""
    rng = random.Random(seed)
    areas = config["areas"]
    # Longer pieces of tunnel get more victims.
    lengths = [max(a["x"][1] - a["x"][0], a["y"][1] - a["y"][0]) for a in areas]
    places = []
    for _ in range(tries):
        if len(places) == count:
            break
        area = rng.choices(areas, weights=lengths)[0]
        x, y = _pick(area, rng)
        if _free(x, y, places, config):
            places.append((x, y, float(area.get("z", 0.0)), rng.uniform(-math.pi, math.pi)))
    if len(places) < count:
        raise ValueError("only {} of {} victims fit; use fewer victims or more areas".format(len(places), count))
    return places
