#!/usr/bin/env python3
"""Extra measures of finished missions, computed afterwards from what each run saved (no new simulation):

    python3 docs/experiments/ek_olcutler.py mine docs/experiments/D-48_final_sinavi_2

Why: other search-and-rescue evaluations also report map quality (RoboCup Rescue Virtual; map IoU in
github.com/RuthiKode/autonomous_rescue_robot), the error along the whole path (ATE RMSE) and how fast the area is covered
(time to 90 % coverage, time to the first victim). The final evaluation (D-48) did not. All true values come from Gazebo
and the floor picture of the world; the robot never used them.

Per run, from RUN/seed_N/:
  map.npz         final SLAM map (-1 unknown, 0 free, 100 occupied), compared with the floor picture of the world
                  (me48b_mission/config/victim_areas_WORLD.yaml: floor = reachable ground, no rock, 1 m of room above)
  track.csv       true pose (robot_*) and the SLAM (map_*) and odometry (odom_*) estimates over time
  detection.log   "victim N found at ... in map" with the simulation time
  exploration.log "mission state: EXPLORE": the start of the mission; all times below count from it

Measures:
  free IoU        cells the map calls free vs. true floor cells: |both| / |either|; strict, and with 0.2 m tolerance
                  (a free cell within 0.2 m of floor counts as right, a floor cell within 0.2 m of free counts as covered)
  free outside    share of the free map cells that are more than 0.2 m away from any floor (map says free where rock is)
  wall error      for every occupied map cell: distance to the nearest non-floor cell (0 if it is on one); median and 95 %.
                  Occupied cells within 1.3 m of a victim box are left out: the person and the crate are real obstacles
                  that the floor picture does not contain.
  false wall      occupied cells more than 0.3 m inside the floor (same exclusion)
  ATE RMSE        root mean square of the horizontal distance true vs. estimated position, samples every 0.5 s; no
                  alignment needed, both are in the frame of the entrance
  first, last     simulation time from the start of the mission to the first and to the last victim found; a victim
                  the camera saw from the entrance before the start counts as 0 s
  t50, t90        time until the camera has looked at 50 % / 90 % of the floor. Replayed on the true path with the
                  view model of the planner (view_planner.py: 60 deg field of view, 1.8-4.5 m, line of sight over the
                  floor picture, camera 0.4 m before the middle of the robot); final share given as "seen"
"""
import csv
import glob
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "me48b_mission", "scripts"))
from victim_placement import load_config  # noqa: E402

TOL = 0.2               # m, tolerance for the map comparison
INSIDE = 0.3            # m, an occupied cell this far inside the floor is a false wall
VICTIM_ZONE = 1.3       # m around a victim box: person and crate (legs reach 0.82 m, view_planner.PERSON_CLEARANCE)
HALF_FOV, NEAR, FAR = math.radians(30), 1.8, 4.5     # view_planner.py: CAMERA_FOV, VIEW_NEAR, VIEW_RANGE
CAMERA_AHEAD = 0.4      # m, as in gorulen_yer.py
VIEW_STEP = 1.0         # s between replayed camera poses


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def distance_to(mask, res, limit):
    """Distance (m) from every cell to the nearest True cell of mask, exact up to `limit`, larger values = limit.
    Brute force over offsets in a disc; enough for small limits."""
    n = int(math.ceil(limit / res))
    out = np.full(mask.shape, float(limit))
    out[mask] = 0.0
    padded = np.pad(mask, n)
    h, w = mask.shape
    for di in range(-n, n + 1):
        for dj in range(-n, n + 1):
            d = math.hypot(di, dj) * res
            if d == 0 or d > limit:
                continue
            hit = padded[n + di:n + di + h, n + dj:n + dj + w]
            out = np.where(hit & (out > d), d, out)
    return out


def truth_grid(config, m):
    """True floor on the cells of the SLAM map (nearest cell of the 0.1 m floor picture)."""
    f = config["floor"]
    h, w = m["cells"].shape
    res, (ox, oy) = float(m["resolution"]), m["origin"][:2]
    x = ox + (np.arange(w) + 0.5) * res
    y = oy + (np.arange(h) + 0.5) * res
    j = np.floor((x - f["origin"][0]) / f["resolution"]).astype(int)
    i = np.floor((y - f["origin"][1]) / f["resolution"]).astype(int)
    H = f["heights"]
    ok_i, ok_j = (i >= 0) & (i < H.shape[0]), (j >= 0) & (j < H.shape[1])
    floor = np.zeros((h, w), bool)
    sub = ~np.isnan(H[np.ix_(i.clip(0, H.shape[0] - 1), j.clip(0, H.shape[1] - 1))])
    floor[np.ix_(ok_i, ok_j)] = sub[np.ix_(ok_i, ok_j)]
    return floor, x, y


def map_quality(config, m, victims):
    cells = m["cells"]
    res = float(m["resolution"])
    floor, x, y = truth_grid(config, m)
    free, occ = cells == 0, cells == 100
    near_floor = distance_to(floor, res, TOL + res) <= TOL
    near_free = distance_to(free, res, TOL + res) <= TOL
    strict = (free & floor).sum() / max((free | floor).sum(), 1)
    tol = ((free & near_floor) | (floor & near_free)).sum() / max((free | floor).sum(), 1)
    outside = (free & ~near_floor).sum() / max(free.sum(), 1)
    X, Y = np.meshgrid(x, y)
    zone = np.zeros(cells.shape, bool)
    for vx, vy in victims:
        zone |= np.hypot(X - vx, Y - vy) < VICTIM_ZONE
    walls = occ & ~zone
    to_rock = distance_to(~floor, res, 2.0)[walls]
    return dict(iou=100 * strict, iou_tol=100 * tol, outside=100 * outside,
                wall_med=float(np.median(to_rock)) if to_rock.size else float("nan"),
                wall_95=float(np.percentile(to_rock, 95)) if to_rock.size else float("nan"),
                false_wall=100 * float((to_rock > INSIDE).mean()) if to_rock.size else float("nan"))


def ate(track):
    t = np.array([float(r["time"]) for r in track])
    keep, last = [], -1e9
    for k, v in enumerate(t):
        if v - last >= 0.5:
            keep.append(k)
            last = v
    def rmse(prefix):
        e = [math.hypot(float(track[k][prefix + "_x"]) - float(track[k]["robot_x"]),
                        float(track[k][prefix + "_y"]) - float(track[k]["robot_y"])) for k in keep]
        e = np.array(e)
        e = e[~np.isnan(e)]
        return float(np.sqrt((e ** 2).mean())) if e.size else float("nan")
    return dict(ate_slam=rmse("map"), ate_odom=rmse("odom"))


def mission_start(path):
    with open(path, errors="replace") as f:
        for line in f:
            g = re.search(r", ([\d.]+)\]: mission state: EXPLORE", line)
            if g:
                return float(g[1])
    return float("nan")


def victim_times(path, start):
    times = {}
    with open(path, errors="replace") as f:
        for line in f:
            g = re.search(r", ([\d.]+)\]: victim (\d+) found at .* in map", line)
            if g and int(g[2]) not in times:
                times[int(g[2])] = max(0.0, float(g[1]) - start)
    return (min(times.values()), max(times.values())) if times else (float("nan"), float("nan"))


def coverage_times(config, track, start):
    """Times when the camera had looked at 50 % and 90 % of the floor, and the final share (replay on the true path)."""
    f = config["floor"]
    H, res, (ox, oy) = f["heights"], f["resolution"], f["origin"][:2]
    fi, fj = np.nonzero(~np.isnan(H))
    cx, cy = ox + (fj + 0.5) * res, oy + (fi + 0.5) * res
    seen = np.zeros(fi.size, bool)
    steps = np.arange(0.0, FAR, res / 2)
    t0, last, curve = start, -1e9, []
    for r in track:
        t = float(r["time"])
        if t - last < VIEW_STEP:
            continue
        last = t
        a = math.radians(float(r["robot_yaw"]))
        px, py = float(r["robot_x"]) + CAMERA_AHEAD * math.cos(a), float(r["robot_y"]) + CAMERA_AHEAD * math.sin(a)
        dx, dy = cx - px, cy - py
        d = np.hypot(dx, dy)
        b = np.arctan2(dy, dx)
        cand = np.nonzero(~seen & (d > NEAR) & (d < FAR) & (np.abs((b - a + math.pi) % (2 * math.pi) - math.pi) < HALF_FOV))[0]
        if cand.size:
            k = steps[None, :]
            sx = px + k * np.cos(b[cand])[:, None]
            sy = py + k * np.sin(b[cand])[:, None]
            before = k < (d[cand][:, None] - res)
            ii = np.floor((sy - oy) / res).astype(int).clip(0, H.shape[0] - 1)
            jj = np.floor((sx - ox) / res).astype(int).clip(0, H.shape[1] - 1)
            blocked = (np.isnan(H[ii, jj]) & before).any(1)
            seen[cand[~blocked]] = True
        curve.append((t - t0, seen.mean()))
    def reach(q):
        return next((t for t, s in curve if s >= q), float("nan"))
    return dict(t50=reach(0.5), t90=reach(0.9), seen=100 * float(seen.mean()))


def main():
    config = load_config(os.path.join(HERE, "..", "..", "me48b_mission", "config", "victim_areas_%s.yaml" % sys.argv[1]))
    out = []
    for folder in sys.argv[2:]:
        for d in sorted(glob.glob(os.path.join(folder, "*_*", "seed_*"))):
            if not os.path.exists(os.path.join(d, "map.npz")):
                continue
            run = os.path.basename(os.path.dirname(d))
            track = rows(os.path.join(d, "track.csv"))
            victims = [(float(r["x"]), float(r["y"])) for r in rows(os.path.join(d, "victims_truth.csv"))]
            r = dict(run=run)
            r.update(map_quality(config, np.load(os.path.join(d, "map.npz")), victims))
            r.update(ate(track))
            start = mission_start(os.path.join(d, "exploration.log"))
            r["first"], r["last"] = victim_times(os.path.join(d, "detection.log"), start)
            r.update(coverage_times(config, track, start))
            print("{run:10s} IoU {iou:5.1f} % (tol {iou_tol:5.1f} %)  free outside {outside:4.1f} %  wall median {wall_med:.2f} m "
                  "95% {wall_95:.2f} m  false wall {false_wall:4.1f} %  ATE slam {ate_slam:.3f} odom {ate_odom:.3f} m  "
                  "first {first:4.0f} s last {last:5.0f} s  t50 {t50:4.0f} s t90 {t90:5.0f} s seen {seen:4.1f} %".format(**r), flush=True)
            out.append(r)
        if not out:
            continue
        keys = [k for k in out[0] if k != "run"]
        with open(os.path.join(folder, "ek_olcutler.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["run"] + keys)
            for r in out:
                w.writerow([r["run"]] + ["%.4f" % r[k] for k in keys])
        print("\n%s, %d runs: mean ± SD (min-max)" % (folder, len(out)))
        for k in keys:
            v = np.array([r[k] for r in out], float)
            v = v[~np.isnan(v)]
            if v.size:
                print("  %-10s %8.3f ± %.3f  (%.3f-%.3f)  n=%d" % (k, v.mean(), v.std(ddof=1) if v.size > 1 else 0, v.min(), v.max(), v.size))
        out = []


if __name__ == "__main__":
    main()
