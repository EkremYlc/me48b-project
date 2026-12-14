#!/usr/bin/env python3
"""Live dashboard of an experiment started with paralel.sh, on http://127.0.0.1:8020 (this computer only). Only reads.

    python3 docs/experiments/pano/pano.py FOLDER "SEEDS" "TITLE" [WORLD]       (needs a ROS environment)

FOLDER and SEEDS as given to paralel.sh; WORLD as in ME48B_WORLD (default test_tunnel). The table at the top comes from the sonuc.txt files next to FOLDER.
"""
import csv
import glob
import http.server
import json
import math
import os
import re
import socket
import subprocess
import sys
import threading
import time

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))


def listen(port):
    """Child process: prints the true position of the robot twice a second until its simulation closes."""
    import rospy
    from nav_msgs.msg import Odometry
    last = [0.0]

    def callback(msg):
        if time.time() - last[0] < 0.5:
            return
        last[0] = time.time()
        p, q = msg.pose.pose.position, msg.pose.pose.orientation
        yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y ** 2 + q.z ** 2))
        print("%.2f %.2f %.2f" % (p.x, p.y, yaw), flush=True)

    rospy.init_node("me48b_dashboard", anonymous=True, disable_signals=True)
    rospy.Subscriber("/ground_truth/odom", Odometry, callback, queue_size=1)
    while not rospy.is_shutdown() and is_open(port):
        time.sleep(3)
    os._exit(0)


def is_open(port):
    with socket.socket() as s:
        s.settimeout(0.3)
        return s.connect_ex(("127.0.0.1", port)) == 0


def rows(path):
    try:
        with open(path) as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def read(path):
    try:
        with open(path, errors="replace") as f:
            return f.read()
    except OSError:
        return ""


class Experiment:
    def __init__(self, folder, seeds, title, world):
        self.folder, self.title = os.path.abspath(folder), title
        with open(os.path.join(self.folder, "ayarlar.txt")) as f:
            self.variants = [line.split("|")[0].strip() for line in f if line.strip()]
        self.runs = [(v, s) for s in seeds for v in self.variants]       # same order and ports as paralel.sh
        self.ports = {run: 11700 + 2 * i for i, run in enumerate(self.runs)}
        mission = os.path.join(HERE, "..", "..", "..", "me48b_mission")
        sys.path.insert(0, os.path.join(mission, "scripts"))
        from victim_placement import load_config
        c = load_config(os.path.join(mission, "config", "victim_areas_%s.yaml" % world))
        self.floor = [[*a["x"], *a["y"]] for a in c.get("areas", []) + c.get("passages", [])]
        if "floor" in c:        # a strip of floor for every 0.2 m
            r, (ox, oy) = c["floor"]["resolution"], c["floor"]["origin"]
            for i, row in enumerate(c["floor"]["heights"][::2]):
                on = [False] + [h == h for h in row] + [False]
                ends = [j for j in range(len(on) - 1) if on[j] != on[j + 1]]
                self.floor += [[round(ox + a * r, 2), round(ox + b * r, 2), round(oy + 2 * i * r, 2), round(oy + (2 * i + 2) * r, 2)]
                               for a, b in zip(ends[::2], ends[1::2])]
        self.obstacles = [[o["x"], o["y"], o["radius"]] for o in c.get("obstacles", [])]
        self.finished = {}
        self.trails, self.listeners = {run: [] for run in self.runs}, {}

    def path(self, run, name=""):
        return os.path.join(self.folder, "%s_%d" % run, "seed_%d" % run[1], name)

    def log(self, run):
        return read(os.path.join(self.folder, "%s_%d.log" % run))

    def follow(self, run, child):
        for line in child.stdout:
            try:
                self.trails[run].append([float(v) for v in line.split()[:3]])
            except ValueError:
                pass

    def watch(self):
        while True:
            for run, port in self.ports.items():
                child = self.listeners.get(run)
                if (child is None or child.poll() is not None) and not os.path.exists(self.path(run, "track.csv")) and is_open(port):
                    env = dict(os.environ, ROS_MASTER_URI="http://127.0.0.1:%d" % port)
                    child = subprocess.Popen([sys.executable, __file__, "--listen", str(port)], env=env, text=True,
                                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                    self.listeners[run] = child
                    threading.Thread(target=self.follow, args=(run, child), daemon=True).start()
            time.sleep(3)

    def state(self, text):
        if not text:
            return "sırada"
        mission = re.findall(r"mission at (\d+) s: (\w+)", text)
        last = mission[-1][1] if mission else None
        if last == "DONE" or text.count("Goal reached") >= 2:
            return "eve döndü"
        if last == "FAILED":
            return "dönemedi"
        if "Error" in text or "== done" in text:
            return "yarıda kaldı"
        return {"EXPLORE": "keşfediyor", "RETURN": "dönüyor"}.get(last, "başlıyor" if not mission else last)

    def describe(self, run):
        """A finished run does not change any more: read its files only once."""
        if run not in self.finished:
            answer = self.read_run(run)
            if "== done" not in self.log(run):
                return answer
            self.finished[run] = answer
        return self.finished[run]

    def read_run(self, run):
        text, trail, seconds, tilt = self.log(run), self.trails[run], None, None
        full = rows(self.path(run, "track.csv"))
        if full:
            trail = [[round(float(r["robot_x"]), 2), round(float(r["robot_y"]), 2), math.radians(float(r["robot_yaw"]))]
                     for r in full[::10] + full[-1:]]
            seconds = round(float(full[-1]["time"]) - float(full[0]["time"]))
            tilt = round(max(float(r["tilt"]) for r in full), 1)
        else:
            reports = re.findall(r"^(\d+) s: victim", text, re.M)
            seconds = int(reports[-1]) if reports else None
        errors = {int(n): float(e) for n, e in re.findall(r"victim (\d) at .*?horizontal error ([\d.]+) m", text)}
        known = re.search(r"known part of the tunnel floor: (\d+)", text)
        return {"variant": run[0], "place": run[1], "state": self.state(text), "trail": trail, "seconds": seconds,
                "tilt": tilt, "known": int(known.group(1)) if known else None, "live": not full and bool(trail),
                "victims": [{"x": float(r["x"]), "y": float(r["y"]), "error": errors.get(int(r["victim"]))}
                            for r in rows(self.path(run, "victims_truth.csv"))]}

    def history(self):
        out = []
        for path in sorted(glob.glob(os.path.join(os.path.dirname(self.folder), "D-*", "sonuc.txt"))):
            name = os.path.basename(os.path.dirname(path))
            for v, n, c, found, e in re.findall(r"^(\w+) +runs (\d+), complete (\d+), victims (\d+), error ([\d.]+)", read(path), re.M):
                out.append({"experiment": name.split("_")[0], "variant": v, "runs": int(n), "complete": int(c),
                            "victims": int(found), "error": float(e)})
        return out

    def project(self):
        """durum.json (kept by hand) and, if ME48B_SINAV names one, the JSON of sinav_ozet.py with the runs of the final evaluation."""
        try:
            with open(os.path.join(HERE, "durum.json")) as f:
                status = json.load(f)
            exam = json.loads(read(os.environ.get("ME48B_SINAV", "")) or "[]")
        except ValueError:
            return None
        ended = [r for r in exam if r["durum"] in ("eve döndü", "dönemedi", "yarıda kaldı")]
        for job in status["isler"]:
            if job.get("sinav"):        # preparing it counts 10 %, the 20 runs the rest
                job["yuzde"] = 10 + round(90 * len(ended) / 20)
        status["yuzde"] = round(sum(j["agirlik"] * j["yuzde"] for j in status["isler"]) / sum(j["agirlik"] for j in status["isler"]))
        status["sinav"] = exam
        return status

    def data(self):
        return {"project": self.project(),
                "time": time.strftime("%H:%M:%S"), "title": self.title, "variants": self.variants,
                "floor": self.floor, "obstacles": self.obstacles,
                "stopped": os.path.exists(os.path.join(self.folder, "durdu")),
                "runs": [self.describe(r) for r in self.runs], "history": self.history(),
                "computer": [[r["time"], int(r["idle_cpu"]), int(r["free_memory"])]
                             for r in rows(os.path.join(self.folder, "kaynak.csv")) if r["free_memory"]]}


class Page(http.server.BaseHTTPRequestHandler):
    experiment = None

    def do_GET(self):
        if self.path == "/data":
            body, kind = json.dumps(self.experiment.data()).encode(), "application/json"
        elif self.path == "/":
            with open(os.path.join(HERE, "pano.html"), "rb") as f:
                body, kind = f.read(), "text/html; charset=utf-8"
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    if sys.argv[1] == "--listen":
        listen(int(sys.argv[2]))
    Page.experiment = Experiment(sys.argv[1], [int(s) for s in sys.argv[2].split()], sys.argv[3],
                                 sys.argv[4] if len(sys.argv) > 4 else "test_tunnel")
    threading.Thread(target=Page.experiment.watch, daemon=True).start()
    print("http://127.0.0.1:8020", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", 8020), Page).serve_forever()
