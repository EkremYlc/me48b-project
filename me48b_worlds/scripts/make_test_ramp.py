#!/usr/bin/env python3
"""Writes worlds/test_rampN_dark.world and me48b_mission/config/victim_areas_test_rampN.yaml for N = 5, 10 and 15 degrees,
and the same with rocky side walls (test_rampN_rocky).

    python3 me48b_worlds/scripts/make_test_ramp.py

A straight tunnel with a hump: flat, up N degrees to HEIGHT, flat, down N degrees, flat. Question: how steep may the floor be
before the 2D LiDAR takes it for a wall (docs/plan.md section 5; docs/experiments, D-40)? People sit only on the flat parts.
"""
import math
import os

HEIGHT, WIDTH, FLAT, TOP, END = 0.6, 3.0, 5.0, 2.5, 9.0     # m; the robot starts at x = 0
THICK, WALL = 0.2, 0.5
HERE = os.path.dirname(os.path.realpath(__file__))
WORLD = '''<?xml version="1.0"?>
<!-- Made by me48b_worlds/scripts/make_test_ramp.py; change that script, not this file.
     Dark like test_tunnel_dark.world (docs/decisions.md, K-020). -->
<sdf version="1.6">
  <world name="test_ramp%d_dark">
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
    <model name="ramp_tunnel">
      <static>true</static>
      <link name="parts">
%s      </link>
    </model>
  </world>
</sdf>
'''
PART = '''        <{0} name="{1}"><pose>{2:.3f} {3:.3f} {4:.3f} 0 {5:.4f} 0</pose><geometry><box><size>{6:.3f} {7:.3f} {8:.3f}</size></box></geometry>{9}</{0}>
'''
GREY = "<material><script><uri>file://media/materials/scripts/gazebo.material</uri><name>Gazebo/Grey</name></script></material>"
AREAS = '''# Where place_victims may put victims in test_ramp{0}_dark.world. Made by me48b_worlds/scripts/make_test_ramp.py.
areas:
  - {{x: [-2, {1:.2f}], y: [-1.5, 1.5], z: 0.0, walls: [y_min, y_max]}}
  - {{x: [{2:.2f}, {3:.2f}], y: [-1.5, 1.5], z: 0.0, walls: [y_min, y_max]}}
passages:
  - {{x: [{1:.2f}, {2:.2f}], y: [-1.5, 1.5]}}
obstacles: []
start: {{x: 0.0, y: 0.0}}
tour_goal: {{x: {4:.2f}, y: 0.0}}
navigation_goal: {{x: {4:.2f}, y: 0.0}}
'''


def box(name, x, y, z, pitch, length, width, height):
    return "".join(PART.format(kind, kind[0] + name, x, y, z, pitch, length, width, height, GREY if kind == "visual" else "")
                   for kind in ("collision", "visual"))


def ramp(name, x0, x1, up, angle):
    """A plate whose upper side goes from the floor at one end to HEIGHT at the other."""
    sign = 1 if up else -1
    x, z = (x0 + x1) / 2 + sign * math.sin(angle) * THICK / 2, HEIGHT / 2 - math.cos(angle) * THICK / 2
    return box(name, x, 0, z, -sign * angle, HEIGHT / math.sin(angle), WIDTH, THICK)


# Rocky walls: blocks that stick out of the side walls at irregular places. In the smooth tunnel every place along it looks the same
# to a 2D LiDAR and the SLAM position slid 1-3 m along it on the ramp (D-46); a real mine wall is not smooth. Only on the left
# wall: the victims sit at the right one (with blocks on both walls three victims did not fit).
BUMPS = [(1.3, 1, 0.30, 0.8), (3.1, 1, 0.25, 1.2), (4.6, 1, 0.35, 0.6), (6.4, 1, 0.30, 0.9), (8.2, 1, 0.25, 1.4), (9.9, 1, 0.35, 0.7),
         (11.7, 1, 0.30, 1.0), (13.2, 1, 0.25, 0.6), (15.0, 1, 0.35, 1.1), (16.9, 1, 0.30, 0.8), (18.5, 1, 0.25, 0.7),
         (20.3, 1, 0.35, 1.2), (22.2, 1, 0.30, 0.9), (24.0, 1, 0.25, 0.6), (25.7, 1, 0.35, 1.0), (27.6, 1, 0.30, 0.8)]   # x, side, depth, length


def make(degrees, rocky=False):
    angle = math.radians(degrees)
    run = HEIGHT / math.tan(angle)
    up, top, down = FLAT + run, FLAT + run + TOP, FLAT + 2 * run + TOP
    last, high = down + END, 3.2
    parts = ramp("up", FLAT, up, True, angle) + ramp("down", top, down, False, angle)
    parts += box("top", (up + top) / 2, 0, HEIGHT / 2, 0, TOP, WIDTH, HEIGHT)
    for name, side in (("left", 1), ("right", -1)):
        parts += box(name, (last - 2) / 2, side * (WIDTH + WALL) / 2, high / 2, 0, last + 2, WALL, high)
    parts += box("back", -2 - WALL / 2, 0, high / 2, 0, WALL, WIDTH + 2 * WALL, high)
    parts += box("front", last + WALL / 2, 0, high / 2, 0, WALL, WIDTH + 2 * WALL, high)
    bumps = [b for b in BUMPS if b[0] + b[3] / 2 < last] if rocky else []
    for i, (x, side, depth, length) in enumerate(bumps):
        parts += box("bump%d" % i, x, side * (WIDTH / 2 - depth / 2), high / 2, 0, length, depth, high)
    name = "test_ramp%d%s" % (degrees, "_rocky" if rocky else "")
    with open(os.path.join(HERE, "..", "worlds", name + "_dark.world"), "w") as f:
        f.write(WORLD.replace("test_ramp%d_dark", name + "_dark") % parts)
    areas = AREAS.replace("test_ramp{0}_dark", name + "_dark")
    if rocky:
        areas = areas.replace("walls: [y_min, y_max]", "walls: [y_min]")
    with open(os.path.join(HERE, "..", "..", "me48b_mission", "config", "victim_areas_%s.yaml" % name), "w") as f:
        f.write(areas.format(degrees, FLAT, down, last, last - 1.7))
    print("%d degrees: hump from x = %.1f to %.1f m, tunnel ends at %.1f m" % (degrees, FLAT, down, last))


if __name__ == "__main__":
    for n in (5, 10, 15):
        make(n)
        make(n, rocky=True)
