#!/usr/bin/env python3
"""Runs on the ramp (D-40): did the robot get over the hump, how far did it lean, and how much of the free floor is wall in the map?
    python3 docs/experiments/rampa_ozet.py docs/experiments/D-40_rampa/10 ..."""
import csv, glob, math, os, re, sys
import numpy as np, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
for folder in sys.argv[1:]:
    n = int(os.path.basename(folder.rstrip("/")))
    with open(HERE + "/../../me48b_mission/config/victim_areas_test_ramp%d.yaml" % n) as f: areas = yaml.safe_load(f)
    hump = areas["passages"][0]["x"]
    for d in sorted(glob.glob(folder + "/*_*/seed_*/")):
        if not os.path.exists(d + "track.csv"): print(d.split("/")[-3], "no track"); continue
        T = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(d + "track.csv"))]
        far = max(t["robot_x"] for t in T); end = T[-1]
        off = max(math.hypot(t["map_x"] - t["robot_x"], t["map_y"] - t["robot_y"]) for t in T if not math.isnan(t["map_x"]))
        people = [(float(v["x"]), float(v["y"])) for v in csv.DictReader(open(d + "victims_truth.csv"))]
        if os.path.exists(d + "map.npz"): m = np.load(d + "map.npz"); g, r, o = m["cells"], float(m["resolution"]), m["origin"]
        elif os.path.exists(d + "map.pgm"):
            raw = open(d + "map.pgm", "rb").read(); h = re.match(rb"P5\s+(?:#.*\n)?(\d+) (\d+)\s+\d+\s", raw); w, hh = int(h[1]), int(h[2])
            p = np.frombuffer(raw[h.end():], np.uint8).reshape(hh, w)[::-1]; g = np.where(p == 0, 100, np.where(p > 250, 0, -1))
            y = yaml.safe_load(open(d + "map.yaml")); r, o = y["resolution"], y["origin"]
        else: g = None
        wall = "no map"
        if g is not None:
            ys, xs = np.nonzero(g > 50); X, Y = o[0] + (xs + .5) * r, o[1] + (ys + .5) * r
            ok = (np.abs(Y) < 1.1) & (X > -1.7) & (X < areas["areas"][1]["x"][1] - .4)
            for a, b in people: ok &= np.hypot(X - a, Y - b) > 1.4
            wall = "false wall cells %d" % ok.sum() + (", at x = %.1f to %.1f" % (X[ok].min(), X[ok].max()) if ok.any() else "")
        found = len([1 for _ in csv.DictReader(open(d + "victims_found.csv"))]) if os.path.exists(d + "victims_found.csv") else 0
        print("%2d deg  %-9s over the hump: %-3s (x %.1f of %.1f)  largest tilt %.1f  back at start: %-3s  SLAM off by %.2f m  victims %d  %.0f s  %s" % (
            n, d.split("/")[-3], "yes" if far > hump[1] else "NO", far, hump[1], max(t["tilt"] for t in T),
            "yes" if math.hypot(end["robot_x"], end["robot_y"]) < 1 else "NO", off, found, end["time"] - T[0]["time"], wall))
