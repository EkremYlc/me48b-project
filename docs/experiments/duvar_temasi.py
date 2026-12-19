#!/usr/bin/env python3
"""Did the robot touch the walls or the rock piles? Computed afterwards from the true path of finished runs (no new simulation):

    python3 docs/experiments/duvar_temasi.py docs/experiments/D-48_final_sinavi_2 [more folders]
    python3 docs/experiments/duvar_temasi.py --check docs/experiments/D-48_final_sinavi_2   # accuracy checks (see below)

Why: "number of collisions" is a measure in docs/plan.md section 3, but evaluate_runs only measures contact with people.

How: the obstacles are the collision meshes of the mine itself (me48b_worlds/models/mine/meshes/walls.stl and rocks.stl; the
model sits at the origin of the world, so the mesh is in the frame of track.csv). They are cut into horizontal slices every 2 cm.
The robot is the collision geometry of the Husky (husky_description, our me48b_husky.urdf.xacro), as two boxes in its frame:
    body    x +-0.494 m, y +-0.285 m, 0.13-0.62 m above the floor (chassis 0.13-0.36 m, sensors on top inside the same outline)
    wheels  x +-0.421 m, y +-0.342 m, 0.05-0.33 m above the floor (wheel radius 0.165 m, centres at x +-0.256, y +-0.285)
"Above the floor" is the floor height under the robot from the floor picture (victim_areas_mine.yaml). A slice segment counts as
obstacle only where the floor picture has no floor, or where it is more than 5 cm above the floor there (so a slope of the floor
itself is not a wall). For every pose of track.csv the smallest distance between the boxes and the obstacle segments is the
clearance; clearance 0 = contact. Contacts closer than 2 s in time form one contact event.

Measures per run: contact events, seconds in contact, smallest clearance, and how many poses are within 5 cm.
Not covered: contact with people and crates (that is evaluate_runs "person"), the curved shape of the wheels (taken as boxes).

--check: besides the measures above
  stall      "blocked" moments that do not need the mesh: the robot is told to move (|forward| > 0.05 m/s or |turn| > 0.1 rad/s)
             but its true position changes less than 1 cm/s and its heading less than 2 deg/s for at least 1 s. (In D-45 and D-48
             there were none, so this check adds nothing there.)
  size       the boxes grown and shrunk by 2 cm: how much the counts depend on the assumed shape.
The accuracy itself was measured against Gazebo's own contact reports in D-51 (docs/experiments/D-51_temas_testi/): five deliberate
contacts, all found as one event each, starting within 0.3 s of Gazebo's; no contact reported while approaching; clearance at
Gazebo's contacts at most 1.2 cm (hence CONTACT = 2 cm); the length of an event is overestimated (resting near a wall counts).
"""
import argparse
import csv
import glob
import math
import os
import struct
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "me48b_mission", "scripts"))
from victim_placement import load_config  # noqa: E402

MESHES = [os.path.join(HERE, "..", "..", "me48b_worlds", "models", "mine", "meshes", m) for m in ("walls.stl", "rocks.stl")]
BOXES = [(0.494, 0.285, 0.13, 0.62), (0.421, 0.342, 0.05, 0.33)]     # half x, half y, low z, high z above the floor
SLICE = 0.02            # m between slices
FLOOR_MARGIN = 0.05     # m; a cut this close to the floor below it is the floor itself
EVENT_GAP = 2.0         # s
CONTACT = 0.02          # m; clearance at or below this counts as contact (calibrated with D-51, see --check)
CELL = 1.0              # m, grid for looking up segments
NEAR = 0.75             # m; farther from every obstacle than this, the clearance is at least 0.1 m and is not computed


def read_stl(path):
    b = open(path, "rb").read()
    n = struct.unpack("<I", b[80:84])[0]
    a = np.frombuffer(b[84:84 + 50 * n], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return a["v"].astype(float)


def slices(tris, levels):
    """{level: array of segments (k, 2, 2)} where the triangles cross the plane z = level."""
    out = {}
    z = tris[:, :, 2]
    for lv in levels:
        hit = (z.min(1) < lv) & (z.max(1) > lv)
        segs = []
        for t in tris[hit]:
            pts = []
            for i, j in ((0, 1), (1, 2), (2, 0)):
                za, zb = t[i, 2], t[j, 2]
                if (za - lv) * (zb - lv) < 0:
                    f = (lv - za) / (zb - za)
                    pts.append(t[i, :2] + f * (t[j, :2] - t[i, :2]))
            if len(pts) == 2:
                segs.append(pts)
        out[lv] = np.array(segs).reshape(-1, 2, 2)
    return out


def floor_lookup(config):
    f = config["floor"]
    H, res, (ox, oy) = f["heights"], f["resolution"], f["origin"][:2]

    def height(x, y):
        i = np.floor((np.asarray(y) - oy) / res).astype(int)
        j = np.floor((np.asarray(x) - ox) / res).astype(int)
        ok = (i >= 0) & (i < H.shape[0]) & (j >= 0) & (j < H.shape[1])
        out = np.full(np.shape(x), np.nan)
        out[ok] = H[i[ok], j[ok]]
        return out
    return height


class Obstacles:
    """Obstacle segments per slice level, binned in a grid for fast lookup."""

    def __init__(self, config):
        tris = np.concatenate([read_stl(m) for m in MESHES])
        self.height = floor_lookup(config)
        lo, hi = np.nanmin(config["floor"]["heights"]), np.nanmax(config["floor"]["heights"])
        self.levels = np.round(np.arange(lo + 0.05 - 0.01, hi + 0.62 + SLICE, SLICE), 3)
        self.bins = {}
        for lv, segs in slices(tris, self.levels).items():
            if not len(segs):
                continue
            mid = segs.mean(1)
            under = self.height(mid[:, 0], mid[:, 1])
            segs = segs[np.isnan(under) | (lv > under + FLOOR_MARGIN)]
            for s in segs:
                x0, y0 = np.floor(s.min(0) / CELL).astype(int)
                x1, y1 = np.floor(s.max(0) / CELL).astype(int)
                for gx in range(x0, x1 + 1):
                    for gy in range(y0, y1 + 1):
                        self.bins.setdefault((lv, gx, gy), []).append(s)
        self.bins = {k: np.array(v) for k, v in self.bins.items()}
        # Cells with any obstacle within NEAR m (all heights): poses elsewhere cannot touch anything (box corners are < 0.61 m away)
        pts = []
        for segs in self.bins.values():
            for f in np.linspace(0, 1, 6):
                pts.append(segs[:, 0] + f * (segs[:, 1] - segs[:, 0]))
        pts = np.concatenate(pts)
        self.g0 = pts.min(0) - 1.0
        size = np.ceil((pts.max(0) + 1.0 - self.g0) / 0.05).astype(int) + 1
        occ = np.zeros((size[1], size[0]), bool)
        ij = ((pts - self.g0) / 0.05).astype(int)
        occ[ij[:, 1], ij[:, 0]] = True
        n = int(NEAR / 0.05)
        self.near_mask = np.zeros_like(occ)
        pad = np.pad(occ, n)
        for di in range(-n, n + 1):
            for dj in range(-n, n + 1):
                if di * di + dj * dj <= n * n:
                    self.near_mask |= pad[n + di:n + di + occ.shape[0], n + dj:n + dj + occ.shape[1]]

    def free_around(self, x, y):
        j, i = int((x - self.g0[0]) / 0.05), int((y - self.g0[1]) / 0.05)
        if 0 <= i < self.near_mask.shape[0] and 0 <= j < self.near_mask.shape[1]:
            return not self.near_mask[i, j]
        return True

    def near(self, lv, x, y, r):
        out = []
        for gx in range(int(math.floor((x - r) / CELL)), int(math.floor((x + r) / CELL)) + 1):
            for gy in range(int(math.floor((y - r) / CELL)), int(math.floor((y + r) / CELL)) + 1):
                s = self.bins.get((lv, gx, gy))
                if s is not None:
                    out.append(s)
        return np.concatenate(out) if out else np.zeros((0, 2, 2))


def seg_box_distance(p, q, hx, hy):
    """Signed distance from segments p-q (robot frame, arrays (n, 2)) to the box |x|<=hx, |y|<=hy: negative = depth inside."""
    # Sample each segment densely; the segments are short (mesh triangles), so 2 cm steps are exact enough.
    length = np.hypot(*(q - p).T)
    k = max(2, int(np.ceil(length.max() / 0.02)) + 1) if len(p) else 2
    t = np.linspace(0, 1, k)[None, :, None]
    pts = p[:, None, :] + t * (q - p)[:, None, :]
    if not len(p):
        return np.inf
    ax, ay = np.abs(pts[..., 0]) - hx, np.abs(pts[..., 1]) - hy
    outside = np.hypot(np.maximum(ax, 0), np.maximum(ay, 0))
    inside = np.minimum(np.maximum(ax, ay), 0)          # negative depth for points inside the box
    return float(np.where((ax <= 0) & (ay <= 0), inside, outside).min())


def clearance(obs, x, y, yaw, grow=0.0):
    if grow <= 0.05 and obs.free_around(x, y):
        return np.inf
    hf = obs.height(np.array([x]), np.array([y]))[0]
    if np.isnan(hf):            # the centre is not over mapped floor (e.g. next to a wall): take the nearest floor
        for r in (0.1, 0.2, 0.3, 0.5):
            hs = obs.height(x + r * np.cos(np.linspace(0, 2 * math.pi, 12)), y + r * np.sin(np.linspace(0, 2 * math.pi, 12)))
            if (~np.isnan(hs)).any():
                hf = np.nanmedian(hs)
                break
        else:
            hf = 0.0
    c, s = math.cos(yaw), math.sin(yaw)
    best = np.inf
    for hx, hy, zlo, zhi in BOXES:
        hx, hy = hx + grow, hy + grow
        r = math.hypot(hx, hy) + 0.5
        for lv in obs.levels[(obs.levels >= hf + zlo) & (obs.levels <= hf + zhi)]:
            segs = obs.near(lv, x, y, r)
            if not len(segs):
                continue
            d = segs - (x, y)
            local = np.stack([d[..., 0] * c + d[..., 1] * s, -d[..., 0] * s + d[..., 1] * c], -1)
            close = (np.abs(local).min(1) < r).all(1)
            if close.any():
                best = min(best, seg_box_distance(local[close, 0], local[close, 1], hx, hy))
    return best


def load_track(path):
    with open(path) as f:
        rows = list(csv.DictReader(f))
    keys = ("time", "robot_x", "robot_y", "robot_yaw", "cmd_forward", "cmd_turn")
    return np.array([[float(r[k]) for k in keys] for r in rows])


def events(times, contact):
    out, start, last = [], None, None
    for t, c in zip(times, contact):
        if c:
            if start is None or t - last > EVENT_GAP:
                if start is not None:
                    out.append((start, last))
                start = t
            last = t
    if start is not None:
        out.append((start, last))
    return out


def stalls(tr):
    """Intervals where the robot was told to move but did not move (1 s or longer)."""
    t, x, y, yaw, fwd, turn = tr.T
    out, start = [], None
    for k in range(1, len(t)):
        dt = t[k] - t[k - 1]
        if dt <= 0:
            continue
        v = math.hypot(x[k] - x[k - 1], y[k] - y[k - 1]) / dt
        w = abs((yaw[k] - yaw[k - 1] + 180) % 360 - 180) / dt
        told = abs(fwd[k]) > 0.05 or abs(turn[k]) > 0.1
        if told and v < 0.01 and w < 2.0:
            start = t[k - 1] if start is None else start
        else:
            if start is not None and t[k - 1] - start >= 1.0:
                out.append((start, t[k - 1]))
            start = None
    return out


def run(obs, track, grow=0.0, shift=0.0):
    c = []
    for t, x, y, yaw, _, _ in track:
        a = math.radians(yaw)
        c.append(clearance(obs, x - shift * math.sin(a), y + shift * math.cos(a), a, grow))
    return np.array(c)


def overlaps(a, b, pad=2.0):
    return any(s - pad <= e2 and s2 - pad <= e for s, e in [a] for s2, e2 in b)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="+")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--world", default="mine")
    args = parser.parse_args()
    config = load_config(os.path.join(HERE, "..", "..", "me48b_mission", "config", "victim_areas_%s.yaml" % args.world))
    obs = Obstacles(config)
    for folder in args.folders:
        results = []
        for d in sorted(glob.glob(os.path.join(folder, "*_*", "seed_*"))):
            path = os.path.join(d, "track.csv")
            if not os.path.exists(path):
                continue
            tr = load_track(path)
            cl = run(obs, tr)
            ev = events(tr[:, 0], cl <= CONTACT)
            r = dict(run=os.path.basename(os.path.dirname(d)), events=len(ev),
                     seconds=sum(e - s for s, e in ev), min_clear=float(cl.min()), within5=100 * float((cl < 0.05).mean()))
            line = "{run:10s} contacts {events:2d}  in contact {seconds:5.1f} s  smallest clearance {min_clear:.3f} m  poses within 5 cm {within5:.2f} %".format(**r)
            if args.check:
                st = stalls(tr)
                r["stalls"] = len(st)
                r["ev_with_stall"] = sum(overlaps(e, st) for e in ev)
                r["stall_with_ev"] = sum(overlaps(s, ev) for s in st)
                for g in (-0.02, 0.02):
                    r["events_grow_%+.2f" % g] = len(events(tr[:, 0], run(obs, tr, grow=g) <= CONTACT))
                line += "  | stalls {stalls}, contacts with a stall {ev_with_stall}/{events}, stalls with a contact {stall_with_ev}/{stalls}".format(**r)
                line += "  | boxes -2 cm: {} contacts, +2 cm: {}".format(r["events_grow_-0.02"], r["events_grow_+0.02"])
                ev_list = "; ".join("%.0f-%.0f s" % (s - tr[0, 0], e - tr[0, 0]) for s, e in ev[:6])
                st_list = "; ".join("%.0f-%.0f s" % (s - tr[0, 0], e - tr[0, 0]) for s, e in st[:6])
                line += "\n           contacts at: %s\n           stalls at:   %s" % (ev_list or "-", st_list or "-")
            print(line, flush=True)
            results.append(r)
        if results:
            keys = [k for k in results[0] if k != "run"]
            with open(os.path.join(folder, "duvar_temasi%s.csv" % ("_kontrol" if args.check else "")), "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["run"] + keys)
                for r in results:
                    w.writerow([r["run"]] + ["%.4f" % r[k] if isinstance(r[k], float) else r[k] for k in keys])
            ev = [r["events"] for r in results]
            print("%s: %d runs, contacts in %d runs, %d contacts in total, %.1f s in contact, smallest clearance %.3f m"
                  % (folder, len(results), sum(e > 0 for e in ev), sum(ev), sum(r["seconds"] for r in results),
                     min(r["min_clear"] for r in results)), flush=True)


if __name__ == "__main__":
    main()
