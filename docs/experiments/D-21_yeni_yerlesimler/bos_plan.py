# When and where move_base got stuck: python3 bos_plan.py FOLDER_WITH_RUNS
import csv, glob, os, re, sys
for d in sorted(glob.glob(sys.argv[1] + "/*/seed_*")):
    T = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(d + "/track.csv"))] if os.path.exists(d + "/track.csv") else []
    if not T: continue
    blocks = []
    for line in open(d + "/move_base.log", errors="replace"):
        line = re.sub(r"\x1b\[[0-9;]*m", "", line); m = re.search(r", ([\d.]+)\]: (.*)", line)
        if not m: continue
        t, text = float(m[1]), m[2]
        kind = "empty plan" if "empty transformed" in text else "no path" if "failed to produce" in text else "recovery" if "recovery behavior started" in text or "Clearing both" in text else "global plan failed" if "Failed to get a plan" in text or "NO PATH" in text else None
        if not kind: continue
        if blocks and blocks[-1][0] == kind and t - blocks[-1][2] < 1.5: blocks[-1][2] = t; blocks[-1][3] += 1
        else: blocks.append([kind, t, t, 1])
    print(os.path.basename(os.path.dirname(d)))
    for kind, a, b, n in blocks:
        q = min(T, key=lambda q: abs(q["time"] - a))
        if n > 3 or kind != "empty plan": print("   %-18s %5.0f-%4.0f s  x%3d  true (%.2f, %.2f) yaw %4.0f  map error (%.2f, %.2f)" % (kind, a - T[0]["time"], b - T[0]["time"], n, q["robot_x"], q["robot_y"], q["robot_yaw"], q["map_x"] - q["robot_x"], q["map_y"] - q["robot_y"]))
