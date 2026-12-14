"""Where should the robot go next, so that the camera sees as much new floor as possible? (docs/decisions.md K-032)

No ROS in here (test/test_view_planner.py). Method: next-best-view. Of the places the robot can reach, take the one with
the highest g(q) = A(q) exp(-LAMBDA L(q)), L = length of the way there (Gonzalez-Banos and Latombe, "Navigation Strategies
for Exploring Indoor Environments", IJRR 21(10-11), 2002, section 4.3, equation 1). There A(q) is the new area the range
sensor would see; here it is the area the CAMERA would see for the first time, because victims are found with the camera.

When no place shows enough new floor any more, the walls are checked: people sit against a wall, and the few square meters
of floor that are left over can hide one (D-36, placement 91: 96 % of the floor seen, one person missed). Then the same rule
runs once more with the length of wall the camera has never seen in place of the floor (next_wall_goal; our own addition).

Everything is computed on a coarse grid (CELL). Angles in radians, lengths in meters, positions in the map frame.
"""
from collections import deque
import math

import numpy as np

CELL = 0.1              # m
FREE, WALL, UNKNOWN = 0, 1, 2

CAMERA_FOV = math.radians(60)       # hfov of the camera (me48b_extras.urdf.xacro)
VIEW_RANGE = 4.5        # m; tags can be read from 5 m (D-04), with some reserve
# Closer than this a tag is above the picture: its upper edge is 1.05 m above the floor (K-025: box on a 0.8 m crate), the
# camera 0.58 m, and the picture ends 14.8 deg above the horizon (half of 46.8 deg, tilted down by 0.15 rad).
VIEW_NEAR = 1.8
RAYS = 72               # rays around a place, 5 degrees apart

DRIVE_CLEARANCE = 0.45  # m from the middle of the robot to a wall while driving (half width 0.33 m); tahmin
TURN_CLEARANCE = 0.70   # m at a viewpoint: the robot turns there (half diagonal with padding 0.67 m)
ROOMY_CLEARANCE = 0.95  # m, preferred: move_base stops up to 0.25 m beside the goal and then refuses to turn (D-32, trials)
PERSON_CLEARANCE = 1.3  # m from the box of a found victim to a viewpoint: the legs reach 0.82 m (victim_placement.py)
SPACING = 0.4           # m between the places that are compared
LAMBDA = 0.15           # 1/m; 5 m further away must show twice as much; tahmin
UNKNOWN_DEPTH = 1.5     # m of unknown floor that counts as new; tahmin
MIN_AREA = 0.7          # m2; less new area than this is not worth a trip; tahmin
AREA_PER_METER = 0.1     # m2 more for every meter of the way there: without it the robot drove 20 m for 0.8 m2 (D-32); tahmin
WALL_RANGE = 5.0        # m; tags were read from here at every angle (D-04)
WALL_FOV = math.radians(52)         # a tag must be completely in the picture
WALL_TOLERANCE = 0.2    # m; the walls of the map move a little while SLAM works, and rays miss cells
MIN_WALL = 0.3          # m of unseen wall worth a trip; the crate with the tags is 0.36 m wide
KEEP = 0.35             # the goal stays as long as it still shows this part of the area it was chosen for; tahmin


def shrink(grid, resolution):
    """Occupancy grid (0..100, -1 unknown) to the coarse grid: a wall wins over unknown, unknown over free."""
    k = int(round(CELL / resolution))
    h, w = grid.shape[0] // k * k, grid.shape[1] // k * k
    blocks = grid[:h, :w].reshape(h // k, k, w // k, k)
    out = np.full((h // k, w // k), FREE, np.uint8)
    out[(blocks < 0).sum(axis=(1, 3)) * 2 > k * k] = UNKNOWN        # mostly unknown
    out[(blocks > 50).any(axis=(1, 3))] = WALL
    return out


def near(mask, radius):
    """Cells up to `radius` from a marked cell."""
    k, out, (h, w) = int(round(radius / CELL)), mask.copy(), mask.shape
    for dy in range(-k, k + 1):
        for dx in range(-k, k + 1):
            if 0 < dx * dx + dy * dy <= k * k:
                out[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] |= \
                    mask[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
    return out


def distances(passable, start):
    """Length of the shortest way from `start` (row, column) to every cell, inf where there is none (breadth first)."""
    out = np.full(passable.shape, np.inf)
    h, w = passable.shape
    if not passable[start]:
        ys, xs = np.nonzero(passable)
        if not len(ys):
            return out
        i = np.argmin((ys - start[0]) ** 2 + (xs - start[1]) ** 2)
        if math.hypot(ys[i] - start[0], xs[i] - start[1]) * CELL > 1.0:
            return out
        start = int(ys[i]), int(xs[i])
    out[start] = 0.0
    queue = deque([start])
    while queue:
        y, x = queue.popleft()
        for b, a in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= b < h and 0 <= a < w and passable[b, a] and out[b, a] == np.inf:
                out[b, a] = out[y, x] + CELL
                queue.append((b, a))
    return out * 0.85       # steps along the grid are longer than the real way (between 1 and 1.41 times)


class ViewPlanner:
    def __init__(self):
        self.seen, self.cells, self.origin, self.wall_seen = None, None, None, None
        self.targets = None                     # wall cells (n, 2) a wall goal is for; None: the goal is for the floor
        self.visited, self.failed = [], []      # (x, y, yaw) and (x, y)
        self.low = np.zeros((0, 2))             # obstacles that are not in the map, e.g. legs (x, y)
        self.goal, self.goal_area, self.goal_way = None, 0.0, 0.0
        angles = np.arange(RAYS) * 2 * math.pi / RAYS
        self.steps = np.arange(1, int(VIEW_RANGE / CELL) + 1)
        self.dy, self.dx = np.outer(np.sin(angles), self.steps), np.outer(np.cos(angles), self.steps)
        self.in_picture = self.steps * CELL >= VIEW_NEAR
        fine = np.radians(np.arange(-math.degrees(WALL_FOV) / 2, math.degrees(WALL_FOV) / 2 + 1))
        self.fine, self.wall_steps = fine, np.arange(1, int(WALL_RANGE / (CELL / 2)) + 1) * CELL / 2
        self.cell_area = self.steps * CELL * CELL * 2 * math.pi / RAYS      # floor that one step of one ray stands for

    def set_map(self, grid, resolution, origin):
        """A new map from SLAM. What the camera has seen is kept, also when the map has grown."""
        cells = shrink(np.asarray(grid), resolution)
        kept = []
        for old in (self.seen, self.wall_seen):
            new = np.zeros(cells.shape, bool)
            if old is not None:
                oy, ox = (int(round((self.origin[k] - origin[k]) / CELL)) for k in (1, 0))
                ys, xs = np.nonzero(old)
                ys, xs = ys + oy, xs + ox
                ok = (ys >= 0) & (xs >= 0) & (ys < new.shape[0]) & (xs < new.shape[1])
                new[ys[ok], xs[ok]] = True
            kept.append(new)
        if self.targets is not None and self.origin is not None:
            self.targets = self.targets + [int(round((self.origin[k] - origin[k]) / CELL)) for k in (1, 0)]
        self.cells, self.origin = cells, origin
        self.seen, self.wall_seen = kept

    def set_low(self, points, window):
        """Obstacles in the robot's local costmap, (n, 2); they replace the old ones in its window (x0, y0, x1, y1)."""
        x, y = self.low.T
        inside = (x > window[0]) & (x < window[2]) & (y > window[1]) & (y < window[3])
        self.low = np.vstack([self.low[~inside], points])

    def index(self, x, y):
        return int((y - self.origin[1]) / CELL), int((x - self.origin[0]) / CELL)

    def position(self, row, column):
        return self.origin[0] + (column + 0.5) * CELL, self.origin[1] + (row + 0.5) * CELL

    def rays(self, rows, columns):
        """Cells on the rays from each place and whether they are visible: (places, rays, steps)."""
        y = np.clip(np.rint(np.asarray(rows)[:, None, None] + self.dy).astype(int), 0, self.cells.shape[0] - 1)
        x = np.clip(np.rint(np.asarray(columns)[:, None, None] + self.dx).astype(int), 0, self.cells.shape[1] - 1)
        visible = np.logical_and.accumulate(self.cells[y, x] != WALL, axis=2)
        return y, x, visible

    def look(self, pose):
        """The camera is at `pose` (x, y, yaw) now: marks the floor it sees."""
        if self.cells is None:
            return
        y, x, visible = self.rays(*[[v] for v in self.index(pose[0], pose[1])])
        turn = (np.arange(RAYS) * 2 * math.pi / RAYS - pose[2] + math.pi) % (2 * math.pi) - math.pi
        visible = visible & (np.abs(turn) <= CAMERA_FOV / 2 - math.radians(2))[None, :, None]
        visible &= self.in_picture
        visible &= self.cells[y, x] == FREE     # unknown floor counts only once it is known
        self.seen[y[visible], x[visible]] = True
        self.look_at_walls(pose)

    def look_at_walls(self, pose):
        """Marks the first wall cell on each ray of the picture."""
        x = (pose[0] + np.outer(np.cos(self.fine + pose[2]), self.wall_steps) - self.origin[0]) / CELL
        y = (pose[1] + np.outer(np.sin(self.fine + pose[2]), self.wall_steps) - self.origin[1]) / CELL
        x, y = np.clip(x.astype(int), 0, self.cells.shape[1] - 1), np.clip(y.astype(int), 0, self.cells.shape[0] - 1)
        wall = self.cells[y, x] == WALL
        ray = np.nonzero(wall.any(axis=1))[0]
        step = wall[ray].argmax(axis=1)
        ok = self.wall_steps[step] >= VIEW_NEAR
        self.wall_seen[y[ray[ok], step[ok]], x[ray[ok], step[ok]]] = True

    def unseen_walls(self, people=()):
        """Wall cells next to known floor that the camera has not seen, (n, 2) rows and columns; not those of people found already."""
        edge = (self.cells == WALL) & near(self.cells == FREE, 1.5 * CELL) & ~near(self.wall_seen, WALL_TOLERANCE)
        rows, columns = np.nonzero(edge)
        x, y = self.position(rows, columns)
        ok = np.ones(len(rows), bool)
        for p in people:
            ok &= np.hypot(x - p[0], y - p[1]) > 1.0
        return np.column_stack([rows[ok], columns[ok]])

    def shows(self, rows, columns, targets):
        """Which wall cells could be in a picture taken at each place: (places, targets), and their directions."""
        dy, dx = targets[:, 0] - rows[:, None], targets[:, 1] - columns[:, None]
        far = np.hypot(dy, dx)
        ok = (far * CELL >= VIEW_NEAR) & (far * CELL <= WALL_RANGE)
        i, j = np.nonzero(ok)
        part = np.linspace(0, 1, int(WALL_RANGE / CELL) + 1)
        y = np.rint(rows[i, None] + dy[i, j, None] * part).astype(int)
        x = np.rint(columns[i, None] + dx[i, j, None] * part).astype(int)
        before = part * far[i, j, None] < far[i, j, None] - 2.5      # the cells right before it are the same wall
        ok[i, j] = ~((self.cells[y, x] == WALL) & before).any(axis=1)
        return ok, np.arctan2(dy, dx)

    def areas(self, rows, columns):
        """New area (m2) the camera would see from each place, per viewing direction: (places, rays)."""
        y, x, visible = self.rays(rows, columns)
        new = visible & self.in_picture & ~self.seen[y, x]
        # unknown floor: only the first UNKNOWN_DEPTH of it, nobody knows what is behind
        new &= np.cumsum((self.cells[y, x] == UNKNOWN) & visible, axis=2) <= int(UNKNOWN_DEPTH / CELL)
        per_ray = (new * self.cell_area).sum(axis=2)
        half = int(round(CAMERA_FOV / 2 / (2 * math.pi / RAYS)))
        return sum(np.roll(per_ray, k, axis=1) for k in range(-half, half + 1))

    def area(self, goal):
        row, column = self.index(goal[0], goal[1])
        return float(self.areas([row], [column])[0, int(round(goal[2] / (2 * math.pi / RAYS))) % RAYS])

    def next_goal(self, pose, people=()):
        """The best place (x, y, yaw) to look from, or None if nothing is worth a trip. people: boxes found so far (x, y)."""
        wall = self.cells == WALL
        free = self.cells == FREE
        way = distances(free & ~near(wall, DRIVE_CLEARANCE), self.index(pose[0], pose[1]))
        # Obstacles outside the map only matter for turning: if they closed the way as well, a leg could end the exploration.
        for x, y in self.low:
            row, column = self.index(x, y)
            if 0 <= row < wall.shape[0] and 0 <= column < wall.shape[1]:
                wall[row, column] = True
        for clearance in (ROOMY_CLEARANCE, TURN_CLEARANCE):     # tight places only when nothing else is left
            goal = self.best(np.isfinite(way) & ~near(wall, clearance), way, people)
            if goal:
                return goal
        for clearance in (ROOMY_CLEARANCE, TURN_CLEARANCE):
            goal = self.next_wall_goal(np.isfinite(way) & ~near(wall, clearance), way, people)
            if goal:
                return goal
        return None

    def next_wall_goal(self, roomy, way, people):
        """The best place to look at walls the camera has not seen; same rule as for the floor, with meters of wall."""
        targets = self.unseen_walls(people)
        rows, columns, x, y = self.candidates(roomy, people)
        if not len(rows) or not len(targets):
            return None
        ok, direction = self.shows(rows, columns, targets)
        yaws = np.arange(RAYS) * 2 * math.pi / RAYS
        turn = np.abs((direction[:, :, None] - yaws + math.pi) % (2 * math.pi) - math.pi) <= WALL_FOV / 2 - math.radians(3)
        meters = (ok[:, :, None] & turn).sum(axis=1) * CELL
        score = np.where(meters >= MIN_WALL - 1e-6, meters, 0) * np.exp(-LAMBDA * way[rows, columns])[:, None]
        i, j = np.unravel_index(np.argmax(score), score.shape)
        if score[i, j] <= 0:
            return None
        good = np.nonzero(score[i] > score[i, j] - 1e-9)[0]         # look at the middle of them, not at the edge of the picture
        middle = np.angle(np.exp(1j * yaws[good]).sum()) % (2 * math.pi)
        j = good[np.argmin(np.abs((yaws[good] - middle + math.pi) % (2 * math.pi) - math.pi))]
        self.targets = targets[ok[i] & turn[i, :, j]]
        self.goal, self.goal_area = (float(x[i]), float(y[i]), float(yaws[j])), float(meters[i, j])
        self.goal_way = float(way[rows[i], columns[i]])
        return self.goal

    def targets_left(self):
        """Meters of the wall this goal is for that the camera has still not seen."""
        seen = near(self.wall_seen, WALL_TOLERANCE)
        y, x = self.targets.T
        ok = (y >= 0) & (x >= 0) & (y < seen.shape[0]) & (x < seen.shape[1])
        return float((~seen[y[ok], x[ok]]).sum()) * CELL

    def candidates(self, roomy, people):
        """Places to compare: rows, columns, x, y."""
        step = int(round(SPACING / CELL))
        raster = np.zeros_like(roomy)
        raster[::step, ::step] = True
        rows, columns = np.nonzero(roomy & raster)
        x, y = self.position(rows, columns)
        ok = np.ones(len(rows), bool)
        for a, b, limit in [(p[0], p[1], PERSON_CLEARANCE) for p in people] + [(p[0], p[1], 0.7) for p in self.failed]:
            ok &= np.hypot(x - a, y - b) > limit
        return rows[ok], columns[ok], x[ok], y[ok]

    def best(self, roomy, way, people):
        rows, columns, x, y = self.candidates(roomy, people)
        if not len(rows):
            return None
        areas = self.areas(rows, columns)
        yaws = np.arange(RAYS) * 2 * math.pi / RAYS
        for a, b, c in self.visited:        # looked from here already: whatever is left can not be seen from here
            same = (np.hypot(x - a, y - b) < SPACING)[:, None] & \
                   (np.abs((yaws - c + math.pi) % (2 * math.pi) - math.pi) < math.radians(25))[None, :]
            areas[same] = 0.0
        areas[areas < (MIN_AREA + AREA_PER_METER * way[rows, columns])[:, None]] = 0.0
        score = areas * np.exp(-LAMBDA * way[rows, columns])[:, None]
        i, j = np.unravel_index(np.argmax(score), score.shape)
        if score[i, j] <= 0:
            return None
        self.goal, self.goal_area, self.targets = (float(x[i]), float(y[i]), float(yaws[j])), float(areas[i, j]), None
        self.goal_way = float(way[rows[i], columns[i]])
        return self.goal

    def still_good(self):
        """Is the goal still worth it, or has the camera seen most of it on the way, or is there no room to turn after all?"""
        # two cells less than in next_goal(), which counts in whole cells: else the same goal is dropped and chosen for ever (D-34)
        if self.goal is None or (np.hypot(*(self.low - self.goal[:2]).T) < TURN_CLEARANCE - 2 * CELL).any():
            return False
        if self.targets is not None:
            return self.targets_left() >= MIN_WALL / 2
        return self.area(self.goal) >= max(MIN_AREA / 2, KEEP * self.goal_area)

    def arrived(self):
        if self.targets is None:
            self.visited.append(self.goal)
        else:       # looked at it as well as possible: never again, so that the check always ends
            ok = (self.targets >= 0).all(axis=1) & (self.targets < self.cells.shape).all(axis=1)
            self.wall_seen[tuple(self.targets[ok].T)] = True
        self.goal = None

    def gave_up(self):
        """move_base did not get there: skip the neighbourhood until forget_failures()."""
        self.failed.append(self.goal[:2])
        self.goal = None

    def forget_failures(self):
        had, self.failed = bool(self.failed), []
        return had

    def seen_part(self):
        free = self.cells == FREE
        return float((self.seen & free).sum()) / max(1, free.sum())
