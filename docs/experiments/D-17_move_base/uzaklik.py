# Closest the robot body came to the people (crate + person) and to walls/obstacles. Run from the root of the repository:
#   python3 docs/experiments/D-17_move_base/uzaklik.py FOLDER...
import csv, glob, math, sys
import numpy as np
import yaml
sys.path.insert(0, "me48b_mission/scripts"); sys.dont_write_bytecode = True
from victim_placement import footprint
C = yaml.safe_load(open("me48b_mission/config/victim_areas_test_tunnel.yaml"))
# outline of the robot, 5 cm steps (footprint of husky_navigation: 1.0 x 0.66 m)
B = [(x, y) for x in np.arange(-.5, .501, .05) for y in (-.33, .33)] + [(x, y) for x in (-.5, .5) for y in np.arange(-.33, .331, .055)]
for folder in sys.argv[1:]:
    for d in sorted(glob.glob(folder + "/seed_*")):
        people = [footprint(float(r["x"]), float(r["y"]), float(r["person_yaw"])) for r in csv.DictReader(open(d + "/victims_truth.csv"))]
        T = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(d + "/track.csv"))]
        best = {}
        for q in T:
            c, s = math.cos(math.radians(q["robot_yaw"])), math.sin(math.radians(q["robot_yaw"]))
            for bx, by in B:
                x, y = q["robot_x"] + c * bx - s * by, q["robot_y"] + s * bx + c * by
                for n, (a, b, e, f) in enumerate(people):
                    inside = min(x - a, b - x, y - e, f - y)
                    g = -inside if inside > 0 else math.hypot(max(a - x, 0, x - b), max(e - y, 0, y - f))
                    k = "kisi %d" % n
                    if g < best.get(k, (9,))[0]: best[k] = (round(g, 2), round(q["robot_x"], 1), round(q["robot_y"], 1))
                w = max(min(x - r["x"][0], r["x"][1] - x, y - r["y"][0], r["y"][1] - y) for r in [{"x": (-2, 12), "y": (-1.5, 1.5)}, {"x": (9, 12), "y": (-1.5, 12)}])
                w = min([w] + [math.hypot(x - o["x"], y - o["y"]) - o["radius"] for o in C["obstacles"]])
                if w < best.get("duvar/engel", (9,))[0]: best["duvar/engel"] = (round(w, 2), round(q["robot_x"], 1), round(q["robot_y"], 1))
        way = sum(math.hypot(b["robot_x"] - a["robot_x"], b["robot_y"] - a["robot_y"]) for a, b in zip(T, T[1:]))
        print(d[-18:], "sure %.0f s, yol %.1f m, egim %.1f" % (T[-1]["time"] - T[0]["time"], way, max(q["tilt"] for q in T)), dict(sorted(best.items())))
