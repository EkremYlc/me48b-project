"""What the rescue team gets: the map with the victims marked on it, and a short text. No ROS in here
(test/test_mission_report.py). mission_manager writes it when the mission ends.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCALE = 4               # pixels per map cell
MARGIN = 1.0            # m around the known part of the map
WALL, FLOOR, UNSEEN, UNKNOWN = (40, 40, 40), (255, 255, 255), (205, 205, 205), (150, 150, 150)
VICTIM, PATH, HOME = (214, 69, 0), (0, 110, 190), (0, 140, 70)


def _font(size):
    for name in ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except (IOError, OSError):
            pass
    return ImageFont.load_default()


def draw(grid, resolution, origin, victims, path=(), seen=None):
    """grid: occupancy (0..100, -1). victims: {number: (x, y)}. path: [(x, y)], first = entrance. seen: floor the camera has
    looked at, same shape as grid, or None. Returns the picture, north (y) up, cropped to the known part."""
    known = np.argwhere(grid >= 0)
    if not len(known):
        return Image.new("RGB", (200, 80), UNKNOWN)
    m = int(MARGIN / resolution)
    (y0, x0), (y1, x1) = np.maximum(known.min(0) - m, 0), np.minimum(known.max(0) + m + 1, grid.shape)
    part = grid[y0:y1, x0:x1]
    rgb = np.empty(part.shape + (3,), np.uint8)
    rgb[:] = UNKNOWN
    rgb[(part >= 0) & (part <= 50)] = FLOOR
    if seen is not None:
        rgb[(part >= 0) & (part <= 50) & ~seen[y0:y1, x0:x1]] = UNSEEN
    rgb[part > 50] = WALL
    image = Image.fromarray(rgb[::-1]).resize((rgb.shape[1] * SCALE, rgb.shape[0] * SCALE), Image.NEAREST)
    pen, per_meter = ImageDraw.Draw(image), SCALE / resolution

    def pixel(x, y):
        return (x - origin[0] - x0 * resolution) * per_meter, image.size[1] - (y - origin[1] - y0 * resolution) * per_meter

    if len(path) > 1:
        pen.line([pixel(*p) for p in path], fill=PATH, width=3)
    font = _font(int(0.45 * per_meter))
    if len(path):
        u, v = pixel(*path[0])
        r = 0.25 * per_meter
        pen.ellipse((u - r, v - r, u + r, v + r), fill=HOME)
        pen.text((u + 1.3 * r, v - 2 * r), "S", fill=HOME, font=font)
    for n, (x, y) in sorted(victims.items()):
        u, v = pixel(x, y)
        r = 0.28 * per_meter
        pen.rectangle((u - r, v - r, u + r, v + r), fill=VICTIM)
        pen.text((u + 1.3 * r, v - 1.6 * r), str(n), fill=VICTIM, font=font)
    bar = [(8, image.size[1] - 10), (8 + 2 * per_meter, image.size[1] - 10)]        # 2 m
    pen.line(bar, fill=(0, 0, 0), width=4)
    pen.text((bar[1][0] + 6, bar[0][1] - 0.4 * per_meter), "2 m", fill=(0, 0, 0), font=font)
    return image


def text(state, reason, seconds, grid, resolution, victims, path=(), seen=None):
    """The report as Markdown."""
    floor = (grid >= 0) & (grid <= 50)
    driven = sum(np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path[:-1], path[1:]))
    lines = ["# Mission report", "",
             "- Result: {} ({})".format("back at the entrance" if state == "DONE" else "NOT back at the entrance", reason),
             "- Mission time: {:.0f} s, {:.0f} m driven".format(seconds, driven),
             "- Floor on the map: {:.0f} m2".format(floor.sum() * resolution ** 2)]
    if seen is not None:
        lines.append("- Floor the camera has looked at: {:.0f} %".format(100.0 * (floor & seen).sum() / max(1, floor.sum())))
    lines += ["- Victims found: {}".format(len(victims)), "",
              "Positions in meters from the entrance; x points into the mine, y to the left.", "",
              "| Victim | x | y |", "|---|---|---|"]
    lines += ["| {} | {:.2f} | {:.2f} |".format(n, x, y) for n, (x, y) in sorted(victims.items())]
    return "\n".join(lines + ["", "![map](map.png)", ""])


def save(folder, state, reason, seconds, grid, resolution, origin, victims, path=(), seen=None):
    folder = os.path.expanduser(folder)
    os.makedirs(folder, exist_ok=True)
    draw(grid, resolution, origin, victims, path, seen).save(os.path.join(folder, "map.png"))
    with open(os.path.join(folder, "report.md"), "w") as f:
        f.write(text(state, reason, seconds, grid, resolution, victims, path, seen))
        if os.path.exists(os.path.join(folder, "victims.jpg")):     # written by victim_photos
            f.write("\n![photos of the victims](victims.jpg)\n")
