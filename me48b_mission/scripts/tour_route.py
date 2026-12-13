"""Route through the test tunnel for victim_drive_test --tour. No ROS in here.

This stands in for navigation, which does not exist yet: it knows the map and the true victim places, so it is only
for tests. Shortest path on a grid with A* (global planning, course syllabus week 10), keeping a margin to everything.
"""
import heapq
import math

from victim_placement import footprint, gap

CELL = 0.1          # m
MARGIN = 0.50       # m, robot center to walls, obstacles and people (the Husky is ~0.69 m wide)
ROOMY = (0.6, 0.7, 0.8, 0.9, 1.0)     # m, every one of these margins that does not fit makes a step more expensive, so that
                                    # the route stays in the middle: at 0.5 m the robot hit a corner (docs/experiments, D-11)
TURN_MARGIN = 0.75  # m, the same where the robot turns around on the spot (it is ~1 m long, half diagonal ~0.6 m)


def _blocked(x, y, config, victims, margin=MARGIN):
    rooms = config["areas"] + config.get("passages", [])

    def inside(px, py):
        return any(r["x"][0] <= px <= r["x"][1] and r["y"][0] <= py <= r["y"][1] for r in rooms)

    if not all(inside(x + margin * math.cos(a), y + margin * math.sin(a)) for a in
               (k * math.pi / 8 for k in range(16))):
        return True
    if any(math.hypot(x - o["x"], y - o["y"]) < o["radius"] + margin for o in config.get("obstacles") or []):
        return True
    return any(gap((x, x, y, y), footprint(*v)) < margin for v in victims)


def plan(start, goal, config, victims, turn=False):
    """[(x, y)] from start to the free place nearest to the goal (a victim may lie on the goal itself), at most
    1.5 m from it. victims: [(x, y, yaw of the person)]. With turn the robot has room to turn around there."""
    def cell(p):
        return round(p[0] / CELL), round(p[1] / CELL)

    first, last, blocked, prices = cell(start), cell(goal), {}, {}

    def free(c):
        if c not in blocked:
            blocked[c] = _blocked(c[0] * CELL, c[1] * CELL, config, victims)
        return not blocked[c]

    def price(c):
        if c not in prices:
            prices[c] = 1 + sum(_blocked(c[0] * CELL, c[1] * CELL, config, victims, m) for m in ROOMY)
        return prices[c]

    reach = int(1.5 / CELL)
    near = [(last[0] + i, last[1] + j) for i in range(-reach, reach + 1) for j in range(-reach, reach + 1)
            if math.hypot(i, j) <= reach and free((last[0] + i, last[1] + j))
            and not (turn and _blocked((last[0] + i) * CELL, (last[1] + j) * CELL, config, victims, TURN_MARGIN))]
    if not near:
        raise ValueError("no free place near the goal of the tour")
    last = min(near, key=lambda c: math.hypot(c[0] - last[0], c[1] - last[1]))
    queue, cost, parent, done = [(0, first)], {first: 0}, {first: None}, set()
    while queue:
        _, here = heapq.heappop(queue)
        if here == last:
            break
        if here in done:
            continue
        done.add(here)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                there = here[0] + dx, here[1] + dy
                if there == here or not free(there):
                    continue
                new = cost[here] + math.hypot(dx, dy) * price(there)
                if new < cost.get(there, float("inf")):
                    cost[there], parent[there] = new, here
                    heapq.heappush(queue, (new + math.hypot(there[0] - last[0], there[1] - last[1]), there))
    else:
        raise ValueError("no way through: a victim or an obstacle blocks the tunnel")
    path = []
    while here is not None:
        path.append((here[0] * CELL, here[1] * CELL))
        here = parent[here]
    return path[::-1]


def corners(path, tolerance=0.15):
    """The few points of the path between which straight lines stay within `tolerance` m of it (Douglas-Peucker)."""
    (ax, ay), (bx, by) = path[0], path[-1]
    length = math.hypot(bx - ax, by - ay)

    def off(p):
        if length < 1e-9:
            return math.hypot(p[0] - ax, p[1] - ay)
        t = max(0.0, min(1.0, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / length ** 2))
        return math.hypot(p[0] - ax - t * (bx - ax), p[1] - ay - t * (by - ay))

    worst = max(range(len(path)), key=lambda i: off(path[i]))
    if off(path[worst]) <= tolerance:
        return [path[0], path[-1]]
    return corners(path[:worst + 1], tolerance)[:-1] + corners(path[worst:], tolerance)
