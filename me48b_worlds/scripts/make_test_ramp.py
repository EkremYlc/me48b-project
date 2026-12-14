#!/usr/bin/env python3
"""Writes worlds/test_rampN_dark.world and me48b_mission/config/victim_areas_test_rampN.yaml for N = 5, 10 and 15 degrees.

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


def make(degrees):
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
    with open(os.path.join(HERE, "..", "worlds", "test_ramp%d_dark.world" % degrees), "w") as f:
        f.write(WORLD % (degrees, parts))
    with open(os.path.join(HERE, "..", "..", "me48b_mission", "config", "victim_areas_test_ramp%d.yaml" % degrees), "w") as f:
        f.write(AREAS.format(degrees, FLAT, down, last, last - 1.7))
    print("%d degrees: hump from x = %.1f to %.1f m, tunnel ends at %.1f m" % (degrees, FLAT, down, last))


if __name__ == "__main__":
    for n in (5, 10, 15):
        make(n)
