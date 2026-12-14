#!/usr/bin/env python3
"""One line per exploration run and one per variant:  python3 docs/experiments/kesif_ozet.py FOLDER"""
import csv, glob, math, os, re, sys
R = {}
for log in sorted(glob.glob(sys.argv[1] + "/*_*.log")):
    v, s = os.path.basename(log)[:-4].rsplit("_", 1)
    d, text = "%s/%s_%s/seed_%s/" % (sys.argv[1], v, s, s), open(log, errors="replace").read()
    T = [{k: float(x) for k, x in r.items()} for r in csv.DictReader(open(d + "track.csv"))] if os.path.exists(d + "track.csv") else []
    mission = re.findall(r"mission at (\d+) s: (\w+)", text)
    e = {n: float(x) for n, x in re.findall(r"victim (\d) at .*?horizontal error ([\d.]+) m", text)}
    known = re.search(r"tunnel floor: (\d+)", text)
    seen = re.search(r"camera has seen: (\d+)", text)
    r = dict(home=bool(mission) and mission[-1][1] == "DONE", e=list(e.values()), t=T[-1]["time"] - T[0]["time"] if T else 0,
             tilt=max([t["tilt"] for t in T] or [0]), known=int(known[1]) if known else 0)
    R.setdefault(v, []).append(r)
    # true speed along the heading, over 0.5 s: below -0.05 m/s the robot drives backwards
    rear = [((b["robot_x"] - a["robot_x"]) * math.cos(math.radians(a["robot_yaw"])) + (b["robot_y"] - a["robot_y"]) * math.sin(math.radians(a["robot_yaw"]))) / max(0.1, b["time"] - a["time"]) < -0.05 for a, b in zip(T, T[5:])]
    back = sum(1 for a, b in zip(rear, rear[1:]) if b and not a)
    print("%-6s %-3s home %-5s %4.0f s (turned back at %s s)  victims %d  worst error %.2f m  known %d %%  %stilt %.1f  backed up %d x  end (%.1f, %.1f)%s" % (
        v, s, r["home"], r["t"], next((m[0] for m in mission if m[1] == "RETURN"), "-"), len(e), max(r["e"] or [0]), r["known"], "camera saw %s %%  " % seen[1] if seen else "", r["tilt"], back,
        T[-1]["robot_x"] if T else 0, T[-1]["robot_y"] if T else 0, "  " + re.findall(r"^\w*Error.*", text, re.M)[-1] if re.findall(r"^\w*Error.*", text, re.M) else ""))
for v, q in R.items():
    e = [x for r in q for x in r["e"]]
    print("%-6s runs %d, complete %d, victims %d, error %.3f m, worst %.2f m, time %.0f s, known %.0f %%, tilt %.1f" % (
        v, len(q), sum(r["home"] for r in q), len(e), sum(e) / max(1, len(e)), max(e or [0]), sum(r["t"] for r in q) / len(q), sum(r["known"] for r in q) / len(q), max(r["tilt"] for r in q)))
