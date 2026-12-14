# One line per run: python3 docs/experiments/D-20_tekerlek_ve_yol_bulma/ozet.py FOLDER_WITH_RUNS   (runs: NAME_SEED/seed_SEED, NAME_SEED.log)
import csv, glob, math, os, re, statistics as st, sys
from collections import defaultdict
ALL = defaultdict(list)
for d in sorted(glob.glob(sys.argv[1] + "/*_*/seed_*")):
    run = os.path.basename(os.path.dirname(d)); text = open(os.path.dirname(d) + ".log", errors="replace").read()
    if not os.path.exists(d + "/track.csv"): print(run, "no track.csv"); continue
    T = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(d + "/track.csv"))]
    e = {n: float(x) for n, x in re.findall(r"victim (\d) at .*?horizontal error ([\d.]+) m", text)}
    rms = lambda a: math.sqrt(st.mean((q[a + "_x"] - q["robot_x"]) ** 2 + (q[a + "_y"] - q["robot_y"]) ** 2 for q in T if q[a + "_x"] == q[a + "_x"]))
    nav = open(d + "/move_base.log", errors="replace").read() if os.path.exists(d + "/move_base.log") else ""
    row = dict(goals=text.count("Goal reached"), time=T[-1]["time"] - T[0]["time"], tilt=max(q["tilt"] for q in T), found=len(e),
               err=st.mean(e.values()) if e else float("nan"), worst=max(e.values(), default=float("nan")), odom=rms("odom"), map=rms("map"),
               empty=nav.count("empty transformed plan"), nopath=nav.count("failed to produce path"), recover=nav.count("recovery behavior started"))
    ALL[run.rsplit("_", 1)[0]].append(row)
    print("%-10s goals %d  %3.0f s  tilt %4.1f  victims %d  error %.2f / %.2f m  rms odom %.2f map %.2f  empty plans %d  no path %d  recoveries %d" % ((run,) + tuple(row.values())))
for m, R in ALL.items():
    print("%-6s runs %d, complete %d, victims %d, error %.3f m, worst %.2f m, odom rms %.2f, map rms %.2f, time %.0f s" % (m, len(R), sum(r["goals"] >= 2 for r in R),
          sum(r["found"] for r in R), st.mean(r["err"] for r in R), max(r["worst"] for r in R), st.mean(r["odom"] for r in R), st.mean(r["map"] for r in R), st.mean(r["time"] for r in R)))
