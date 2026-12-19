#!/usr/bin/env python3
"""Reduce Gazebo's contact log (gz topic -e .../physics/contacts) to the side contacts of the Husky with the mine:
one line per contact point whose normal is not vertical (|normal z| < 0.5): wheels and body touching walls or rocks, not the
wheels standing on the floor. Usage: parse_contacts.py contacts.txt out.csv"""
import re
import sys

out = open(sys.argv[2], "w")
out.write("time,robot_part,obstacle,px,py,pz,nx,ny,nz,depth\n")
block, depth, n, kept = {}, 0, 0, 0
key = None
for line in open(sys.argv[1], errors="replace"):
    s = line.strip()
    if s == "contact {":
        block = {"pos": [], "nor": [], "depth": []}
        key = None
        continue
    if not block and not s.startswith("contact"):
        continue
    m = re.match(r"collision1: \"(.*)\"", s)
    if m:
        block["c1"] = m[1]
        continue
    m = re.match(r"collision2: \"(.*)\"", s)
    if m:
        block["c2"] = m[1]
        continue
    if s in ("position {", "normal {"):
        key = "pos" if s.startswith("position") else "nor"
        block[key].append([0.0, 0.0, 0.0])
        continue
    m = re.match(r"([xyz]): (\S+)", s)
    if m and key:
        block[key][-1]["xyz".index(m[1])] = float(m[2])
        continue
    if s == "}":
        key = None
        continue
    m = re.match(r"depth: (\S+)", s)
    if m:
        block["depth"].append(float(m[1]))
        continue
    m = re.match(r"sec: (\d+)", s)
    if m:
        block["sec"] = int(m[1])
        continue
    m = re.match(r"nsec: (\d+)", s)
    if m and "sec" in block:
        t = block["sec"] + int(m[1]) * 1e-9
        c1, c2 = block.get("c1", ""), block.get("c2", "")
        if c1.startswith("mine"):
            c1, c2 = c2, c1
        if c1.startswith("husky") and c2.startswith("mine"):
            for p, q, d in zip(block["pos"], block["nor"], block["depth"] or [0.0] * len(block["pos"])):
                n += 1
                if abs(q[2]) < 0.5:
                    kept += 1
                    out.write("%.3f,%s,%s,%.4f,%.4f,%.4f,%.3f,%.3f,%.3f,%.4f\n" % (t, c1.split("::")[1], c2.split("::")[-1], *p, *q, d))
        block = {}
print("contact points husky-mine:", n, "side contacts kept:", kept)
