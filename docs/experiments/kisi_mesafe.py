#!/usr/bin/env python3
"""Smallest distance between the robot body and the real legs of the people, per run (0 = touched):
    python3 docs/experiments/kisi_mesafe.py FOLDER"""
import csv, glob, math, os, re, sys
import numpy as np
mesh = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../me48b_worlds/models/victim_person/meshes/rescue_randy.dae")).read()
v = np.array(re.search(r'<float_array[^>]*POSITION[^>]*>([^<]*)', mesh)[1].split(), float).reshape(-1, 3) * 1e-4 + (-.65, -.1, -.618)     # pose in model.sdf
low = v[v[:, 2] < .35][::3]     # the robot body is below 0.35 m
R = {}
for d in sorted(glob.glob(sys.argv[1] + "/*/seed_*/")):
    if not os.path.exists(d + "track.csv"): continue
    P = np.vstack([np.c_[float(q["x"]) + c * low[:, 0] - s * low[:, 1], float(q["y"]) + s * low[:, 0] + c * low[:, 1]]
                   for q in csv.DictReader(open(d + "victims_truth.csv")) for c, s in [(math.cos(float(q["person_yaw"])), math.sin(float(q["person_yaw"])))]])
    best = 9
    for r in list(csv.DictReader(open(d + "track.csv")))[::2]:
        a = math.radians(float(r["robot_yaw"])); p = P - (float(r["robot_x"]), float(r["robot_y"])); c, s = math.cos(a), math.sin(a)
        x, y = np.abs(p[:, 0] * c + p[:, 1] * s) - .5, np.abs(-p[:, 0] * s + p[:, 1] * c) - .335      # body 1.0 x 0.67 m
        best = min(best, np.hypot(np.maximum(x, 0), np.maximum(y, 0)).min())
    R.setdefault(d.split("/")[-3].rsplit("_", 1)[0], []).append((d.split("/")[-3], best))
for k, q in R.items():
    print("%-8s runs %d, touched %d, closer than 5 cm %d, median %.2f m   %s" % (k, len(q), sum(b == 0 for _, b in q), sum(b < .05 for _, b in q), np.median([b for _, b in q]), " ".join("%s:%.2f" % (n.split("_")[1], b) for n, b in q)))
