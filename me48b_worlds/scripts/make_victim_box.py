#!/usr/bin/env python3
"""Generates the Gazebo model of a victim's tag box: a box with a different AprilTag on each of its 4 sides.

    python3 make_victim_box.py 0        # writes models/victim_box_0 (tag IDs 0-3)
    python3 make_victim_box.py 0 1 2    # several victims: victim N gets tag IDs 4N .. 4N+3

The four IDs differ because apriltag_ros drops a tag ID that it sees twice in one image (remove_duplicates), and
two sides are visible when the box is seen from a corner. See docs/kazazede_tespiti.md.

It also rewrites me48b_mission/config/apriltag_tags.yaml, which tells apriltag_ros where the four tags of every
box in models/ are, so the model and the detector always agree.

Tag images come from github.com/AprilRobotics/apriltag-imgs (needs internet). A tag36h11 image is 10x10 cells: the
8x8 black square, whose side is the "tag size" that apriltag_ros expects, and a white border of one cell.
"""
import argparse
import io
import math
import os
import re
import urllib.request

from PIL import Image

TAG_SIZE = 0.20             # m, side of the black square ('size' in the apriltag_ros tags.yaml)
CELL = TAG_SIZE / 8         # m
FACE_CELLS = 12             # image (10 cells) plus one more white cell on each side
BOX = CELL * FACE_CELLS     # m, side of the box (0.30)
GAP = 0.001                 # m, tags sit just outside the box so that the surfaces do not flicker
PX_PER_CELL = 32
URL = "https://raw.githubusercontent.com/AprilRobotics/apriltag-imgs/master/tag36h11/tag36_11_{:05d}.png"
MODELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models")
TAGS_YAML = os.path.join(MODELS, "..", "..", "me48b_mission", "config", "apriltag_tags.yaml")

# Outward normal of each side, in tag ID order: +x, +y, -x, -y
NORMALS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def make_texture(first_id):
    """The four faces side by side in one image."""
    face = FACE_CELLS * PX_PER_CELL
    atlas = Image.new("L", (4 * face, face), 255)
    for i in range(4):
        data = urllib.request.urlopen(URL.format(first_id + i), timeout=30).read()
        tag = Image.open(io.BytesIO(data)).convert("L")
        if tag.size != (10, 10):
            raise ValueError("unexpected tag image size: {}".format(tag.size))
        tag = tag.resize((10 * PX_PER_CELL, 10 * PX_PER_CELL), Image.NEAREST)
        atlas.paste(tag, (i * face + PX_PER_CELL, PX_PER_CELL))
    return atlas.convert("RGB")


def make_mesh():
    """Vertices, normals and texture coordinates of the four sides (v = 0 is the bottom of the image)."""
    h = BOX / 2
    d = h + GAP
    points, normals, uvs = [], [], []
    for i, (nx, ny) in enumerate(NORMALS):
        rx, ry = -ny, nx        # image-right direction for someone looking at this side from outside
        for side, up in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            points.append((nx * d + side * rx * h, ny * d + side * ry * h, h + up * h))
            normals.append((nx, ny, 0))
            uvs.append(((i + (side + 1) / 2) / 4, (up + 1) / 2))
    triangles = [4 * i + k for i in range(4) for k in (0, 1, 2, 0, 2, 3)]
    return points, normals, uvs, triangles


def source(name, rows, params):
    values = " ".join("{:.6g}".format(v) for row in rows for v in row)
    accessor = "".join('<param name="{}" type="float"/>'.format(p) for p in params)
    return ('<source id="{n}"><float_array id="{n}-a" count="{c}">{v}</float_array><technique_common>'
            '<accessor source="#{n}-a" count="{r}" stride="{s}">{a}</accessor></technique_common></source>').format(
                n=name, c=len(rows) * len(params), v=values, r=len(rows), s=len(params), a=accessor)


def make_dae():
    points, normals, uvs, triangles = make_mesh()
    return """<?xml version="1.0" encoding="utf-8"?>
<COLLADA xmlns="http://www.collada.org/2005/11/COLLADASchema" version="1.4.1">
  <asset><unit name="meter" meter="1"/><up_axis>Z_UP</up_axis></asset>
  <library_images><image id="tags-img"><init_from>tags.png</init_from></image></library_images>
  <library_effects><effect id="tags-fx"><profile_COMMON>
    <newparam sid="surf"><surface type="2D"><init_from>tags-img</init_from></surface></newparam>
    <newparam sid="samp"><sampler2D><source>surf</source></sampler2D></newparam>
    <technique sid="common"><lambert>
      <diffuse><texture texture="samp" texcoord="UV"/></diffuse>
    </lambert></technique>
  </profile_COMMON></effect></library_effects>
  <library_materials><material id="tags-mat"><instance_effect url="#tags-fx"/></material></library_materials>
  <library_geometries><geometry id="tags-geo"><mesh>
    {positions}
    {normals}
    {uvs}
    <vertices id="tags-vtx"><input semantic="POSITION" source="#tags-pos"/></vertices>
    <triangles material="mat" count="{count}">
      <input semantic="VERTEX" source="#tags-vtx" offset="0"/>
      <input semantic="NORMAL" source="#tags-nrm" offset="1"/>
      <input semantic="TEXCOORD" source="#tags-uv" offset="2" set="0"/>
      <p>{indices}</p>
    </triangles>
  </mesh></geometry></library_geometries>
  <library_visual_scenes><visual_scene id="scene"><node id="tags">
    <instance_geometry url="#tags-geo"><bind_material><technique_common>
      <instance_material symbol="mat" target="#tags-mat">
        <bind_vertex_input semantic="UV" input_semantic="TEXCOORD" input_set="0"/>
      </instance_material>
    </technique_common></bind_material></instance_geometry>
  </node></visual_scene></library_visual_scenes>
  <scene><instance_visual_scene url="#scene"/></scene>
</COLLADA>
""".format(positions=source("tags-pos", points, "XYZ"), normals=source("tags-nrm", normals, "XYZ"),
           uvs=source("tags-uv", uvs, "ST"), count=len(triangles) // 3,
           indices=" ".join("{0} {0} {0}".format(t) for t in triangles))


SDF = """<?xml version="1.0"?>
<!-- Generated by me48b_worlds/scripts/make_victim_box.py; change the script, not this file.
     Tag IDs {first}-{last} on the +x, +y, -x, -y sides. The origin is the center of the bottom of the box. -->
<sdf version="1.6">
  <model name="{name}">
    <static>true</static>
    <link name="link">
      <collision name="box">
        <pose>0 0 {half:.3f} 0 0 0</pose>
        <geometry><box><size>{box:.3f} {box:.3f} {box:.3f}</size></box></geometry>
      </collision>
      <visual name="box">
        <pose>0 0 {half:.3f} 0 0 0</pose>
        <geometry><box><size>{box:.3f} {box:.3f} {box:.3f}</size></box></geometry>
        <material><ambient>0.8 0.3 0.05 1</ambient><diffuse>0.8 0.3 0.05 1</diffuse></material>
      </visual>
      <visual name="tags">
        <geometry><mesh><uri>model://{name}/meshes/tags.dae</uri></mesh></geometry>
      </visual>
    </link>
  </model>
</sdf>
"""

CONFIG = """<?xml version="1.0"?>
<model>
  <name>{name}</name>
  <version>1.0</version>
  <sdf version="1.6">model.sdf</sdf>
  <description>Tag box of victim {victim}: tag36h11 IDs {first}-{last}, tag size {size:.2f} m.</description>
</model>
"""


def write_model(victim):
    name = "victim_box_{}".format(victim)
    first = 4 * victim
    info = dict(name=name, victim=victim, first=first, last=first + 3, box=BOX, half=BOX / 2, size=TAG_SIZE)
    texture = make_texture(first)
    root = os.path.join(MODELS, name)
    os.makedirs(os.path.join(root, "meshes"), exist_ok=True)
    texture.save(os.path.join(root, "meshes", "tags.png"), optimize=True)
    for path, text in (("meshes/tags.dae", make_dae()), ("model.sdf", SDF.format(**info)),
                       ("model.config", CONFIG.format(**info))):
        with open(os.path.join(root, path), "w", newline="\n") as f:
            f.write(text)
    print("{}: tag IDs {}-{}".format(os.path.normpath(root), first, first + 3))


def write_tags_yaml():
    """One tag bundle per box. The bundle origin is the center of the box, its axes are the axes of the model."""
    boxes = [re.match(r"victim_box_(\d+)$", name) for name in os.listdir(MODELS)]
    lines = ["# Generated by me48b_worlds/scripts/make_victim_box.py; change the script, not this file.",
             "# One bundle per victim box; poses are relative to the center of the box.",
             "standalone_tags: []",
             "tag_bundles:"]
    for victim in sorted(int(m.group(1)) for m in boxes if m):
        lines += ["  - name: victim_box_{}".format(victim), "    layout:"]
        for i, (nx, ny) in enumerate(NORMALS):
            # Tag frame in apriltag_ros (common_functions.cpp): x right, y up, z out of the tag. For the +x side
            # that is the quaternion (0.5, 0.5, 0.5, 0.5); the other sides are the same, turned about z.
            c, s = math.cos(i * math.pi / 4), math.sin(i * math.pi / 4)
            qw, qx, qy, qz = (c - s) / 2, (c - s) / 2, (c + s) / 2, (c + s) / 2
            d = BOX / 2 + GAP
            lines.append("      - {{id: {}, size: {:.3f}, x: {:.4f}, y: {:.4f}, z: 0.0, "
                         "qw: {:.8f}, qx: {:.8f}, qy: {:.8f}, qz: {:.8f}}}".format(
                             4 * victim + i, TAG_SIZE, nx * d, ny * d, qw, qx, qy, qz))
    os.makedirs(os.path.dirname(TAGS_YAML), exist_ok=True)
    with open(TAGS_YAML, "w", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(os.path.normpath(TAGS_YAML))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("victims", type=int, nargs="+", help="victim numbers, starting from 0")
    for number in parser.parse_args().victims:
        write_model(number)
    write_tags_yaml()
