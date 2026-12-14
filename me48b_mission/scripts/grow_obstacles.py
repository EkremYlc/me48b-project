"""Closes the places where the robot does not fit. No ROS in here (test/test_grow_obstacles.py)."""
import numpy as np

OCCUPIED = 50       # occupancy above this is an obstacle (gmapping publishes 0, 100 and -1)


def grow_obstacles(grid, cells):
    """Free cells up to `cells` cells from an obstacle become obstacles; unknown cells stay unknown."""
    grid = np.asarray(grid)
    out, known = grid.copy(), np.argwhere(grid >= 0)
    if not len(known) or cells <= 0:
        return out
    (y0, x0), (y1, x1) = known.min(0), known.max(0) + 1     # only the known part: most of the map is empty
    part = grid[y0:y1, x0:x1]
    wall, near = part > OCCUPIED, np.zeros(part.shape, bool)
    h, w = part.shape
    for dy in range(-min(cells, h - 1), min(cells, h - 1) + 1):
        for dx in range(-min(cells, w - 1), min(cells, w - 1) + 1):
            if dx * dx + dy * dy <= cells * cells:
                near[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] |= \
                    wall[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
    out[y0:y1, x0:x1][near & (part >= 0)] = 100
    return out
