"""Picks random places for the victim boxes. No ROS in here, so it can be tested on any computer
(test/test_victim_placement.py). Used by the place_victims script.
"""
import math
import os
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

GAP_TO_ROCK = 0.05              # m, between the person and a wall that is not straight (worlds with a floor picture)
LANE = 1.6                      # m, at least this much floor stays free in front of the legs, so that the Husky gets past


def load_config(path):
    """The area file of a world. If it names a picture of the floor (me48b_worlds/scripts/make_mine.py), config["floor"]
    also gets "heights": rows from small to large y, height in m, nan where there is no floor."""
    import yaml
    with open(path) as f:
        config = yaml.safe_load(f)
    if "floor" in config:
        import numpy as np
        from PIL import Image
        grey = np.array(Image.open(os.path.join(os.path.dirname(os.path.abspath(path)), config["floor"]["image"])), float)[::-1]
        config["floor"]["heights"] = np.where(grey > 0, (grey - 101) / 100, float("nan"))
    return config


def floor_height(config, x, y):
    """Height of the floor at x, y, nan where there is none. Only for worlds with a floor picture."""
    f = config["floor"]
    i, j = int((y - f["origin"][1]) // f["resolution"]), int((x - f["origin"][0]) // f["resolution"])
    h = f["heights"]
    return float(h[i, j]) if 0 <= i < h.shape[0] and 0 <= j < h.shape[1] else float("nan")


def _fits(x, y, yaw, config, front=0.0):
    """Everything under the crate and the person is floor, and `front` m before the legs too."""
    c, s = math.cos(yaw), math.sin(yaw)
    x0, x1, y0, y1 = FOOTPRINT
    nx, ny = int((x1 - x0) / 0.1) + 1, int((y1 - y0 + front) / 0.1) + 1
    for i in range(nx + 1):
        for j in range(ny + 1):
            px, py = x0 + (x1 - x0) * i / nx, y1 - (y1 - y0 + front) * j / ny
            if math.isnan(floor_height(config, x + c * px - s * py, y + s * px + c * py)):
                return False
    return True


def _pick_on_floor(config, rng):
    """A place with the back to the nearest wall, for tunnels that are not straight; None if this try did not work."""
    f = config["floor"]
    rows, columns = f["heights"].shape
    x, y = (o + rng.random() * n * f["resolution"] for o, n in zip(f["origin"], (columns, rows)))
    if math.isnan(floor_height(config, x, y)):
        return None
    # the shortest way to a wall, in steps of 10 degrees
    def reach(a):
        d = 0.0
        while d < 4.0 and not math.isnan(floor_height(config, x + d * math.cos(a), y + d * math.sin(a))):
            d += 0.05
        return d
    to_wall = min((math.radians(10 * k) for k in range(36)), key=reach)
    if reach(to_wall) >= 4.0:
        return None
    yaw = to_wall - math.pi / 2         # +y of the person model points to the wall
    d = reach(to_wall)
    while d > 0 and not _fits(x + d * math.cos(to_wall), y + d * math.sin(to_wall), yaw, config):
        d -= 0.05                       # from the wall back into the tunnel until crate and person fit
    if d <= 0:
        return None
    d -= GAP_TO_ROCK
    x, y = x + d * math.cos(to_wall), y + d * math.sin(to_wall)
    if not _fits(x, y, yaw, config, front=LANE):
        return None
    return x, y, math.atan2(math.sin(yaw), math.cos(yaw)), floor_height(config, x, y)


def _place_on_floor(count, config, rng, tries):
    places, start = [], config["start"]
    for _ in range(tries):
        if len(places) == count:
            return places
        spot = _pick_on_floor(config, rng)
        if spot and math.hypot(spot[0] - start["x"], spot[1] - start["y"]) >= START_GAP \
                and all(math.hypot(spot[0] - p[0], spot[1] - p[1]) >= 2 * VICTIM_GAP for p in places):
            places.append((spot[0], spot[1], spot[3], rng.uniform(-math.pi, math.pi), spot[2]))
    raise ValueError("only {} of {} victims fit".format(len(places), count))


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
    if "floor" in config:
        return _place_on_floor(count, config, rng, tries)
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
