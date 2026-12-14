#!/usr/bin/env python3
"""Where could a person sit in the mine without being seen on this drive? For many random places (the same rules as the real ones)
it checks on the true path of a finished run whether the tag box was in the picture long enough. Gives a better estimate of the
missed people than the five real ones of a run, but it does not know about the people that would change the path:
    python3 docs/experiments/gorulen_yer.py WORLD RUN/seed_N/track.csv ..."""
import csv, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + "/../../me48b_mission/scripts")
from victim_placement import load_config, place
NEAR, FAR, HALF, LONG = 1.8, 4.5, math.radians(27), 0.6     # m, m, half field of view, s in the picture (5 measurements count)


def places(config, n):
    out, seed = [], 100000
    while len(out) < n:
        out += [(p[0], p[1]) for p in place(5, config, seed)]
        seed += 1
    return out[:n]


def in_view(track, spot, config):
    """Seconds the box was in the picture, with a free line of sight over the floor."""
    f, (x, y) = config["floor"], spot
    a = np.radians(track[:, 3]); cx, cy = track[:, 1] + .4 * np.cos(a), track[:, 2] + .4 * np.sin(a)
    d = np.hypot(x - cx, y - cy); b = np.arctan2(y - cy, x - cx)
    ok = (d > NEAR) & (d < FAR) & (np.abs((b - a + math.pi) % (2 * math.pi) - math.pi) < HALF)
    s = 0.0
    for i in np.nonzero(ok)[0]:
        k = np.arange(0, d[i] - .3, .05)
        r = ((cy[i] + k * math.sin(b[i]) - f["origin"][1]) / f["resolution"]).astype(int)
        c = ((cx[i] + k * math.cos(b[i]) - f["origin"][0]) / f["resolution"]).astype(int)
        h = f["heights"]
        s += 0.2 * (not np.isnan(h[r.clip(0, h.shape[0] - 1), c.clip(0, h.shape[1] - 1)]).any())
    return s


if __name__ == "__main__":
    config = load_config(HERE + "/../../me48b_mission/config/victim_areas_%s.yaml" % sys.argv[1])
    spots = places(config, 600)
    for path in sys.argv[2:]:
        with open(path) as f:
            t = np.array([[float(r[k]) for k in ("time", "robot_x", "robot_y", "robot_yaw")] for r in csv.DictReader(f)])
        keep, last = [], -9
        for i, v in enumerate(t[:, 0]):
            if v - last >= .19: keep.append(i); last = v
        missed = [p for p in spots if in_view(t[keep], p, config) < LONG]
        print("%s  missed %d of %d places (%.1f %%)  e.g. %s" % ("/".join(path.split("/")[-4:-2]), len(missed), len(spots), 100 * len(missed) / len(spots),
              " ".join("(%.0f,%.0f)" % p for p in missed[:12])))
