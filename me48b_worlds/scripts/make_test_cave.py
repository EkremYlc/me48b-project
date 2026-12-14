#!/usr/bin/env python3
"""Writes test_cave_dark.world and victim_areas_test_cave.yaml: a small made-up cave with junctions, for exploration.

    python3 me48b_worlds/scripts/make_test_cave.py          (from the root of the repository)

A step between the L-shaped test tunnel and the real cave: two junctions, two dead ends, a narrow passage and a room,
uneven walls, flat floor. Change the lists below and run it again; do not edit the two files by hand.
"""
import os
import random

HEIGHT = 2.5
# The floor: rectangles (x min, x max, y min, y max) in meters, with the walls along which victims may sit.
#   None: no victims there (junctions, corners, the narrow passage)
FLOOR = [
    ((-2, 5, -1.5, 1.5), ["y_min", "y_max"]),       # entrance; the robot starts at (0, 0) and looks along +x
    ((5, 8, -1.5, 1.5), None),                      # junction: ahead or left
    ((5, 8, 1.5, 7), ["x_min", "x_max"]),           # left branch
    ((5, 8, 7, 10), None),
    ((-1, 5, 7, 10), ["y_min", "y_max"]),           # its dead end
    ((8, 14, -1.5, 1.5), ["y_min", "y_max"]),       # main tunnel
    ((14, 17, -1.5, 1.5), None),
    ((14, 17, -7.8, -1.5), ["x_min", "x_max"]),     # turns right
    ((14, 17, -10, -7.8), None),
    ((6, 14, -10, -7.8), None),                     # narrow passage, 2.2 m
    ((1, 6, -11, -6), ["x_min", "y_min", "y_max"]),   # room at the end
]
ROCKS = [(2.2, 1.2, 0.35), (9.3, -1.2, 0.4), (7.7, 6.8, 0.35), (16.6, -1.9, 0.35), (1.7, -10.4, 0.45)]     # x, y, radius
MATERIAL = ("<material><script><uri>file://media/materials/scripts/gazebo.material</uri>"
            "<name>Gazebo/{}</name></script></material>")
rng = random.Random(48)


def on_floor(x, y):
    return any(x0 < x < x1 and y0 < y < y1 for (x0, x1, y0, y1), _ in FLOOR)


def edges():
    """Pieces of the outline, between neighbouring corner coordinates: (x, y, length, direction to the rock)."""
    xs = sorted({v for r, _ in FLOOR for v in r[:2]})
    ys = sorted({v for r, _ in FLOOR for v in r[2:]})
    for a, b in zip(xs, xs[1:]):
        for y in ys:
            up, down = on_floor((a + b) / 2, y + 0.01), on_floor((a + b) / 2, y - 0.01)
            if up != down:
                yield "x", a, b, y, -1 if up else 1
    for a, b in zip(ys, ys[1:]):
        for x in xs:
            right, left = on_floor(x + 0.01, (a + b) / 2), on_floor(x - 0.01, (a + b) / 2)
            if right != left:
                yield "y", a, b, x, -1 if right else 1


def box(n, x, y, yaw, sx, sy):
    pose = "<pose>{:.3f} {:.3f} {:.3f} 0 0 {:.3f}</pose>".format(x, y, HEIGHT / 2, yaw)
    shape = "<geometry><box><size>{:.3f} {:.3f} {}</size></box></geometry>".format(sx, sy, HEIGHT)
    return ('        <collision name="c{0}">{1}{2}</collision>\n        <visual name="v{0}">{1}{2}{3}</visual>\n'
            .format(n, pose, shape, MATERIAL.format("Grey")))


def walls():
    parts, corners = [], set()
    for axis, a, b, at, side in edges():
        pieces = max(1, round((b - a) / 1.2))
        length = (b - a) / pieces
        for i in range(pieces):
            along = a + (i + 0.5) * length
            # the face of the piece lies 0 to 0.2 m behind the outline, so the tunnel never gets narrower than drawn
            across = at + side * (0.25 + rng.uniform(0.04, 0.2))
            turn, size = rng.uniform(-0.1, 0.1), length + 0.1
            parts.append((along, across, turn, size, 0.5) if axis == "x" else (across, along, turn, 0.5, size))
        corners |= {(a, at), (b, at)} if axis == "x" else {(at, a), (at, b)}
    for x, y in sorted(corners):        # closes the gaps at the corners
        for sx in (-1, 1):
            for sy in (-1, 1):
                if not on_floor(x + sx * 0.01, y + sy * 0.01):
                    parts.append((x + sx * 0.3, y + sy * 0.3, 0, 0.6, 0.6))
    return "".join(box(n, *p) for n, p in enumerate(parts))


def rock(n, x, y, r):
    shape = "<geometry><cylinder><radius>{}</radius><length>{}</length></cylinder></geometry>".format(r, HEIGHT)
    return ('    <model name="rock_{0}"><static>true</static><pose>{1} {2} {3} 0 0 0</pose><link name="link">\n'
            '      <collision name="c">{4}</collision><visual name="v">{4}{5}</visual></link></model>\n'
            .format(n, x, y, HEIGHT / 2, shape, MATERIAL.format("DarkGrey")))


WORLD = """<?xml version="1.0"?>
<!-- Made by me48b_worlds/scripts/make_test_cave.py; change that script, not this file.
     Dark like test_tunnel_dark.world (docs/decisions.md, K-020). -->
<sdf version="1.6">
  <world name="test_cave_dark">
    <include><uri>model://ground_plane</uri></include>
    <scene>
      <ambient>0.02 0.02 0.02 1</ambient>
      <background>0 0 0 1</background>
      <shadows>0</shadows>
    </scene>
    <physics type="ode">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1</real_time_factor>
      <real_time_update_rate>1000</real_time_update_rate>
    </physics>
    <model name="cave">
      <static>true</static>
      <link name="walls">
{}      </link>
    </model>
{}  </world>
</sdf>
"""


def areas():
    text = ["# Where place_victims may put victims in test_cave_dark.world. Made by me48b_worlds/scripts/make_test_cave.py.",
            "areas:"]
    row = "  - {{x: [{}, {}], y: [{}, {}], z: 0.0, walls: [{}]}}"
    text += [row.format(*r, ", ".join(w)) for r, w in FLOOR if w]
    text += ["passages:"] + ["  - {{x: [{}, {}], y: [{}, {}]}}".format(*r) for r, w in FLOOR if not w]
    text += ["obstacles:"] + ["  - {{x: {}, y: {}, radius: {}}}".format(*r) for r in ROCKS]
    return "\n".join(text + ["start: {x: 0.0, y: 0.0}", ""])


if __name__ == "__main__":
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    with open(os.path.join(root, "me48b_worlds", "worlds", "test_cave_dark.world"), "w") as f:
        f.write(WORLD.format(walls(), "".join(rock(n, *r) for n, r in enumerate(ROCKS))))
    with open(os.path.join(root, "me48b_mission", "config", "victim_areas_test_cave.yaml"), "w") as f:
        f.write(areas())
