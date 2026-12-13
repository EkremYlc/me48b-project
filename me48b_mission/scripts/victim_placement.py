"""Picks random places for the victim boxes. No ROS in here, so it can be tested on any computer
(test/test_victim_placement.py). Used by the place_victims script.
"""
import math
import random

# Distances are measured to the center of the box. The person next to it reaches 1.13 m along the wall and, with the
# legs, 0.82 m away from the box into the tunnel (me48b_worlds/models/victim_person).
WALL_DISTANCE = (0.25, 0.45)    # m, wall to box
END_MARGIN = 1.2                # m, kept free at both ends of an area
OBSTACLE_GAP = 2.0              # m, edge of an obstacle to box: the Husky (~0.7 m wide) still fits in between
START_GAP = 2.5                 # m, robot start to box
VICTIM_GAP = 3.0                # m, between two victims
PASSAGE = 1.2                   # m, kept free between a person (not just the box) and an obstacle or another person,
                                # so that a victim never closes the tunnel for the Husky

# Crate and person around the box center, in the frame of the victim_person model: x min, x max, y min, y max (m).
FOOTPRINT = (-1.13, 0.19, -0.82, 0.21)

# Direction from the tunnel to each wall, as the yaw that turns the +y side of the person model to it.
WALL_YAW = {"y_max": 0.0, "x_min": math.pi / 2, "y_min": math.pi, "x_max": -math.pi / 2}


def _pick(area, rng):
    wall = rng.choice(area["walls"])
    axis, end = wall.split("_")
    low, high = area[axis]
    distance = rng.uniform(*WALL_DISTANCE)
    across = low + distance if end == "min" else high - distance
    other = "y" if axis == "x" else "x"
    along = rng.uniform(area[other][0] + END_MARGIN, area[other][1] - END_MARGIN)
    return ((across, along) if axis == "x" else (along, across)) + (WALL_YAW[wall],)


def footprint(x, y, person_yaw):
    """x min, x max, y min, y max of crate and person in the world. Walls, and so people, are along x or y."""
    c, s = round(math.cos(person_yaw)), round(math.sin(person_yaw))
    xs, ys = zip(*((x + c * px - s * py, y + s * px + c * py) for px in FOOTPRINT[:2] for py in FOOTPRINT[2:]))
    return min(xs), max(xs), min(ys), max(ys)


def gap(a, b):
    """Distance between two rectangles given like in footprint()."""
    return math.hypot(max(a[0] - b[1], b[0] - a[1], 0), max(a[2] - b[3], b[2] - a[3], 0))


def _leaves_passage(person, places, config):
    return (all(gap(person, (o["x"], o["x"], o["y"], o["y"])) >= o["radius"] + PASSAGE
                for o in config.get("obstacles") or [])
            and all(gap(person, footprint(p[0], p[1], p[4])) >= PASSAGE for p in places))


def _free(x, y, places, config):
    def distance(other):
        return math.hypot(x - other[0], y - other[1])

    start = config["start"]
    return (distance((start["x"], start["y"])) >= START_GAP
            and all(distance((o["x"], o["y"])) >= o["radius"] + OBSTACLE_GAP for o in config.get("obstacles") or [])
            and all(distance(p) >= VICTIM_GAP for p in places))


def place(count, config, seed, tries=10000):
    """Returns [(x, y, floor z, yaw of the box, yaw of the person)] for `count` victims. The same seed and config always give the same places."""
    rng = random.Random(seed)
    areas = config["areas"]
    # Longer pieces of tunnel get more victims.
    lengths = [max(a["x"][1] - a["x"][0], a["y"][1] - a["y"][0]) for a in areas]
    places = []
    for _ in range(tries):
        if len(places) == count:
            break
        area = rng.choices(areas, weights=lengths)[0]
        x, y, person_yaw = _pick(area, rng)
        if _free(x, y, places, config) and _leaves_passage(footprint(x, y, person_yaw), places, config):
            places.append((x, y, float(area.get("z", 0.0)), rng.uniform(-math.pi, math.pi), person_yaw))
    if len(places) < count:
        raise ValueError("only {} of {} victims fit; use fewer victims or more areas".format(len(places), count))
    return places
