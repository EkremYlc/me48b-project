#!/usr/bin/env python3
"""Draws the plan of the test cave, with the victims of some seeds:  python3 draw_test_cave.py OUT.png [SEED...]"""
import math
import os
import re
import sys

import yaml
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "me48b_mission", "scripts"))
from victim_placement import footprint, place      # noqa: E402

K = 30      # pixels per meter


def at(x, y):
    return (x + 4) * K, (12 - y) * K


with open(os.path.join(ROOT, "me48b_mission", "config", "victim_areas_test_cave.yaml")) as f:
    config = yaml.safe_load(f)
with open(os.path.join(ROOT, "me48b_worlds", "worlds", "test_cave_dark.world")) as f:
    world = f.read()
image = Image.new("RGB", (23 * K, 25 * K), "white")
draw = ImageDraw.Draw(image)
for m in re.finditer(r'<collision name="c\d+"><pose>(\S+) (\S+) \S+ 0 0 (\S+)</pose><geometry><box><size>(\S+) (\S+)', world):
    x, y, a, sx, sy = map(float, m.groups())
    draw.polygon([at(x + c * math.cos(a) - s * math.sin(a), y + c * math.sin(a) + s * math.cos(a))
                  for c, s in ((-sx / 2, -sy / 2), (sx / 2, -sy / 2), (sx / 2, sy / 2), (-sx / 2, sy / 2))], fill="gray")
for o in config["obstacles"]:
    r = o["radius"]
    draw.ellipse([*at(o["x"] - r, o["y"] + r), *at(o["x"] + r, o["y"] - r)], fill="black")
draw.ellipse([*at(-0.3, 0.3), *at(0.3, -0.3)], fill="blue")
for seed, color in zip(sys.argv[2:], ("red", "green", "orange", "purple", "brown")):
    for p in place(3, config, int(seed)):
        a, b, c, d = footprint(p[0], p[1], p[4])
        draw.rectangle([*at(a, d), *at(b, c)], outline=color, width=3)
image.save(sys.argv[1])
