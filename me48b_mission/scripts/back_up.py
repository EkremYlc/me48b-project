"""Is the robot stuck against something, and is there room to drive backwards? No ROS in here (test/test_back_up.py)."""
import math

import numpy as np

# Robot around base_link (m), as in me48b_navigation/config/move_base/costmap_common.yaml
LENGTH, WIDTH = 1.0, 0.66
STEP = 0.03         # m, finer than a cell
LETHAL = 100        # value of an obstacle cell in a published costmap


def _cells(grid, resolution, origin, pose, x_range, y_range):
    """Values of the cells under a rectangle in the robot frame; outside the grid counts as unknown (-1)."""
    x, y = np.meshgrid(np.arange(*x_range, STEP), np.arange(*y_range, STEP))
    c, s = math.cos(pose[2]), math.sin(pose[2])
    i = np.floor((pose[1] + s * x + c * y - origin[1]) / resolution).astype(int)
    j = np.floor((pose[0] + c * x - s * y - origin[0]) / resolution).astype(int)
    inside = (i >= 0) & (j >= 0) & (i < grid.shape[0]) & (j < grid.shape[1])
    return np.where(inside, grid[np.clip(i, 0, grid.shape[0] - 1), np.clip(j, 0, grid.shape[1] - 1)], -1)


def stuck(grid, resolution, origin, pose, margin=0.25):
    """Something is inside or within `margin` of the robot, so that it can hardly turn any more.

    With 0.12 m the robot stayed 0.12-0.20 m in front of a column without backing up (docs/experiments, D-25).
    """
    x, y = LENGTH / 2 + margin, WIDTH / 2 + margin
    return bool((_cells(grid, resolution, origin, pose, (-x, x), (-y, y)) >= LETHAL).any())


def room_behind(grid, resolution, origin, pose, distance, margin=0.08, wall=LETHAL):
    """The strip that the robot needs to drive `distance` backwards is known and free of obstacles (cells >= `wall`).
    A negative distance: the same in front of the robot."""
    y = WIDTH / 2 + margin
    x = (-LENGTH / 2 - distance - margin, -LENGTH / 2) if distance > 0 else (LENGTH / 2, LENGTH / 2 - distance + margin)
    strip = _cells(grid, resolution, origin, pose, x, (-y, y))
    return bool(((strip >= 0) & (strip < wall)).all())
