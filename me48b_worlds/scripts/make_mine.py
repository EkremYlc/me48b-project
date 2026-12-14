#!/usr/bin/env python3
"""Cuts our mine out of the big SubT cave and closes it with rock falls (docs/decisions.md, K-033).

    python3 me48b_worlds/scripts/make_mine.py PATH/TO/cave_world.obj [DRAWING.png]

The obj comes from github.com/LTU-RAI/gazebo_cave_world (MIT), commit 62ed2f3, worlds/models/cave_world/meshes; only needed
to run this script again, the results are in git:
  me48b_worlds/models/mine/meshes/{walls,rocks}.stl   the piece of the cave; rock falls and rock piles made here
  me48b_worlds/worlds/mine_dark.world
  me48b_mission/config/mine_floor.png + victim_areas_mine.yaml   where the floor is (white), for placing victims and measuring

The robot starts at (0, 0) and looks along +x into the mine. Our frame is the cave's, turned by 180 degrees.
"""
import collections
import math
import os
import random
import struct
import sys

import numpy as np

START = (1.5, 0.6)                      # in the cave's frame; there the robot looks along -x
BOX = (-40.0, 9.0, -11.0, 31.0)         # what is kept of the cave (x min, x max, y min, y max), its frame
# Rock falls close these tunnels: middle (x, y), direction of the tunnel (degrees), half width, all in the cave's frame
FALLS = [(5.5, 0.6, 0, 4.0), (-6.0, -6.0, 90, 4.5), (-26.5, -8.0, 90, 4.0), (-35.0, 0.3, 0, 4.0), (-25.5, 28.5, 90, 5.0), (3.0, 20.0, 0, 4.0)]
# Rock piles in the way: x, y, radius, in the cave's frame
PILES = [(-12.0, 1.8, 0.7), (-17.5, -1.2, 0.6), (-27.8, 10.0, 0.6), (-13.0, 18.8, 0.7), (-5.2, 13.5, 0.6), (-31.5, 20.0, 0.5)]
# Uneven floor, only in mine_uneven_dark.world: x, y, radius in OUR frame, and how high the bumps are at most (m)
PATCHES, BUMP = [(15.5, 0.8, 2.4), (6.8, -10.5, 2.4), (15.0, -20.0, 2.4), (25.5, -12.0, 2.4)], 0.05
R = 0.1                                 # m, floor grid
STEEP = 12                              # degrees; steeper ground does not count as floor
rng = random.Random(48)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def load(path):
    vertices, faces = [], []
    with open(path, errors="replace") as f:
        for line in f:
            if line.startswith("v "):
                vertices.append([float(a) for a in line.split()[1:4]])
            elif line.startswith("f "):
                i = [int(a.split("/")[0]) for a in line.split()[1:]]
                i = [a - 1 if a > 0 else len(vertices) + a for a in i]
                faces += [(i[0], i[k], i[k + 1]) for k in range(1, len(i) - 1)]
    v = np.array(vertices)
    # as in the original world: turned 90 degrees around x, then moved
    v = np.c_[v[:, 0], -v[:, 2], v[:, 1]] + (6.43376, -21.2842, 0.0)
    return v[np.array(faces)]


def ours(points):
    """The cave's frame to ours."""
    return np.stack([START[0] - points[..., 0], START[1] - points[..., 1], points[..., 2]], axis=-1)


def save_stl(path, triangles):
    n = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
    data = np.zeros(len(triangles), dtype=[("n", "<f4", 3), ("p", "<f4", (3, 3)), ("a", "<u2")])
    data["n"], data["p"] = n, triangles
    with open(path, "wb") as f:
        f.write(b"made by make_mine.py".ljust(80) + struct.pack("<I", len(triangles)) + data.tobytes())


def heap(x, y, half_length, half_width, height, angle=0.0, step=0.25):
    """A pile of rock: steep sides, rough top. Triangles in the frame of x, y."""
    nx, ny = int(2 * half_length / step) + 1, int(2 * half_width / step) + 1
    u, v = np.linspace(-1, 1, nx), np.linspace(-1, 1, ny)
    c, s = math.cos(angle), math.sin(angle)
    top = np.zeros((nx, ny, 3))
    for i in range(nx):
        for j in range(ny):
            edge = max(abs(u[i]), abs(v[j])) if half_width > 2 else math.hypot(u[i], v[j])
            h = height * min(1.0, max(0.0, 1.02 - edge) * 4) * rng.uniform(0.8, 1.15)
            a, b = u[i] * half_length + rng.uniform(-0.06, 0.06), v[j] * half_width + rng.uniform(-0.06, 0.06)
            top[i, j] = x + c * a - s * b, y + s * a + c * b, h - 0.3       # the foot is below the uneven floor
    p, q, r, t = top[:-1, :-1], top[1:, :-1], top[1:, 1:], top[:-1, 1:]
    return np.concatenate([np.stack([p, q, r], 2).reshape(-1, 3, 3), np.stack([p, r, t], 2).reshape(-1, 3, 3)])


def bumps(x, y, radius, height, step=0.1):
    """A round patch of smooth bumps, 0 at its edge, at most `height` high."""
    n = int(2 * radius / step) + 1
    w = np.linspace(-radius, radius, n)
    u, v = np.meshgrid(w, w, indexing="ij")
    waves = sum(np.sin(2 * math.pi * (u * math.cos(a) + v * math.sin(a)) / length + phase)
                for a, length, phase in ((rng.uniform(0, math.pi), rng.uniform(0.7, 1.4), rng.uniform(0, 6.28)) for _ in range(6)))
    waves = (waves - waves.min()) / (waves.max() - waves.min())
    z = height * waves * np.clip((radius - np.hypot(u, v)) / 0.6, 0, 1) - 0.002       # the edge ends just under the floor
    top = np.stack([x + u, y + v, z], axis=-1)
    p, q, r, t = top[:-1, :-1], top[1:, :-1], top[1:, 1:], top[:-1, 1:]
    return np.concatenate([np.stack([p, q, r], 2).reshape(-1, 3, 3), np.stack([p, r, t], 2).reshape(-1, 3, 3)])


def surfaces(triangles):
    """Heights of the not quite vertical surfaces over each floor cell."""
    out = collections.defaultdict(list)
    n = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    flat = np.abs(n[:, 2]) > 0.05 * np.linalg.norm(n, axis=1)
    for a, b, c in triangles[flat]:
        lo, hi = np.minimum(np.minimum(a, b), c), np.maximum(np.maximum(a, b), c)
        xs = np.arange(math.ceil(lo[0] / R - 0.5), math.floor(hi[0] / R - 0.5) + 1)
        ys = np.arange(math.ceil(lo[1] / R - 0.5), math.floor(hi[1] / R - 0.5) + 1)
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if not len(xs) or not len(ys) or abs(d) < 1e-12:
            continue
        x, y = np.meshgrid((xs + 0.5) * R, (ys + 0.5) * R)
        u = ((b[1] - c[1]) * (x - c[0]) + (c[0] - b[0]) * (y - c[1])) / d
        v = ((c[1] - a[1]) * (x - c[0]) + (a[0] - c[0]) * (y - c[1])) / d
        z = u * a[2] + v * b[2] + (1 - u - v) * c[2]
        for i, j in np.argwhere((u >= -1e-9) & (v >= -1e-9) & (u + v <= 1 + 1e-9)):
            out[int(xs[j]), int(ys[i])].append(z[i, j])
    return out


def floor(cave, rocks):
    """{cell: height} of the floor the robot can reach from (0, 0): not steeper than STEEP, 1 m of room above, no rock on it."""
    heights, stones = surfaces(cave), surfaces(rocks)
    step = math.tan(math.radians(STEEP)) * R + 0.01
    start = (0, 0)
    reached = {start: min(heights[start], key=abs)}
    queue = collections.deque([start])
    while queue:
        c = queue.popleft()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            e = c[0] + d[0], c[1] + d[1]
            if e in reached or e not in heights:
                continue
            z = min(heights[e], key=lambda h: abs(h - reached[c]))
            if abs(z - reached[c]) > step or any(z + 0.15 < h < z + 1.0 for h in heights[e]) or any(h > z + 0.03 for h in stones.get(e, [])):
                continue
            reached[e] = z
            queue.append(e)
    return reached


MODEL = """<?xml version="1.0"?>
<!-- Made by me48b_worlds/scripts/make_mine.py. walls.stl is a piece of cave_world from github.com/LTU-RAI/gazebo_cave_world,
     Copyright LTU-RAI, MIT License (LICENSE in this folder). rocks.stl is our own. -->
<sdf version="1.6">
  <model name="{0}">
    <static>true</static>
    <link name="link">
{1}    </link>
  </model>
</sdf>
"""
PART = """      <collision name="{0}"><geometry><mesh><uri>model://{2}/meshes/{0}.stl</uri></mesh></geometry></collision>
      <visual name="{0}"><geometry><mesh><uri>model://{2}/meshes/{0}.stl</uri></mesh></geometry>
        <material><script><uri>file://media/materials/scripts/gazebo.material</uri><name>Gazebo/{1}</name></script></material></visual>
"""
WORLD = """<?xml version="1.0"?>
<!-- Made by me48b_worlds/scripts/make_mine.py; change that script, not this file. The mine of our final experiments
     (docs/decisions.md, K-033). Dark like test_tunnel_dark.world (K-020). No ground plane: the floor is part of the mesh. -->
<sdf version="1.6">
  <world name="{0}">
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
{1}  </world>
</sdf>
"""


def main():
    cave = load(sys.argv[1])
    middle = cave.mean(axis=1)
    cave = cave[(middle[:, 0] > BOX[0]) & (middle[:, 0] < BOX[1]) & (middle[:, 1] > BOX[2]) & (middle[:, 1] < BOX[3])]
    rocks = [heap(x, y, 1.2, w, 3.0, math.radians(a)) for x, y, a, w in FALLS] + [heap(x, y, r, r, 1.5, step=0.12) for x, y, r in PILES]
    cave, rocks = ours(cave), ours(np.concatenate(rocks))
    zero = min(surfaces(cave[(np.abs(cave.mean(axis=1)[:, :2]) < 3).all(axis=1)])[0, 0], key=abs)
    cave[..., 2] -= zero
    reached = floor(cave, rocks)
    model = os.path.join(ROOT, "me48b_worlds", "models", "mine")
    os.makedirs(os.path.join(model, "meshes"), exist_ok=True)
    save_stl(os.path.join(model, "meshes", "walls.stl"), cave)
    save_stl(os.path.join(model, "meshes", "rocks.stl"), rocks)
    with open(os.path.join(model, "model.sdf"), "w") as f:
        f.write(MODEL.format("mine", PART.format("walls", "Grey", "mine") + PART.format("rocks", "DarkGrey", "mine")))
    with open(os.path.join(model, "model.config"), "w") as f:
        f.write('<?xml version="1.0"?>\n<model>\n  <name>mine</name>\n  <version>1.0</version>\n  <sdf version="1.6">model.sdf</sdf>\n'
                "  <description>Piece of the LTU-RAI SubT cave (MIT) closed with rock falls</description>\n</model>\n")
    with open(os.path.join(ROOT, "me48b_worlds", "worlds", "mine_dark.world"), "w") as f:
        f.write(WORLD.format("mine_dark", "    <include><uri>model://mine</uri></include>\n"))
    # the same mine with an uneven floor in four places
    uneven = os.path.join(ROOT, "me48b_worlds", "models", "mine_bumps")
    os.makedirs(os.path.join(uneven, "meshes"), exist_ok=True)
    save_stl(os.path.join(uneven, "meshes", "bumps.stl"), np.concatenate([bumps(x, y, r, BUMP) for x, y, r in PATCHES]))
    with open(os.path.join(uneven, "model.sdf"), "w") as f:
        f.write(MODEL.format("mine_bumps", PART.format("bumps", "DarkGrey", "mine_bumps")))
    with open(os.path.join(uneven, "model.config"), "w") as f:
        f.write('<?xml version="1.0"?>\n<model>\n  <name>mine_bumps</name>\n  <version>1.0</version>\n  <sdf version="1.6">model.sdf</sdf>\n'
                "  <description>Patches of uneven floor for the mine</description>\n</model>\n")
    with open(os.path.join(ROOT, "me48b_worlds", "worlds", "mine_uneven_dark.world"), "w") as f:
        f.write(WORLD.format("mine_uneven_dark", "    <include><uri>model://mine</uri></include>\n    <include><uri>model://mine_bumps</uri></include>\n"))

    from PIL import Image
    cells = np.array(list(reached))
    low = cells.min(0) - 5
    size = cells.max(0) - low + 6
    heights = np.zeros((size[1], size[0]), np.uint8)        # 0 = no floor, else 1 + (height + 1 m) / 1 cm
    for (i, j), z in reached.items():
        heights[j - low[1], i - low[0]] = int(np.clip(round((z + 1.0) * 100), 0, 253)) + 1
    Image.fromarray(heights[::-1]).save(os.path.join(ROOT, "me48b_mission", "config", "mine_floor.png"))
    for name in "mine", "mine_uneven":
        with open(os.path.join(ROOT, "me48b_mission", "config", "victim_areas_{}.yaml".format(name)), "w") as f:
            f.write("# The floor of the mine. Made by me48b_worlds/scripts/make_mine.py.\n"
                    "# Grey value of the picture: 0 = no floor, else height in cm + 101. Upper row = largest y.\n"
                    "floor: {{image: mine_floor.png, resolution: {}, origin: [{:.1f}, {:.1f}]}}\nstart: {{x: 0.0, y: 0.0}}\nvictims: 5\n".format(R, *(low * R)))
    z = np.array(list(reached.values()))
    print("%d + %d triangles, %.0f m2 of floor, x %.1f to %.1f, y %.1f to %.1f, height %.2f to %.2f m" % (
        len(cave), len(rocks), len(cells) * R * R, *(cells[:, 0].min() * R, cells[:, 0].max() * R, cells[:, 1].min() * R, cells[:, 1].max() * R), z.min(), z.max()))
    if len(sys.argv) > 2:
        Image.fromarray(heights[::-1]).point(lambda v: 60 if v == 0 else min(255, max(120, 180 + (v - 101) * 2))).resize((size[0] * 3, size[1] * 3)).save(sys.argv[2])


if __name__ == "__main__":
    main()
