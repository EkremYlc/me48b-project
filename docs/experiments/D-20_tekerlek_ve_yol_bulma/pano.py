#!/usr/bin/env python3
"""Live dashboard of D-20 on http://127.0.0.1:8020 (this computer only). Only reads; needs a ROS environment.

    python3 docs/experiments/D-20_tekerlek_ve_yol_bulma/pano.py
"""
import csv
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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from durum import look      # noqa: E402

ORDER = [(m, s) for s in (2, 1, 3, 4, 5) for m in ("yeni", "eski")]      # as in calistir.sh
PORTS = {run: 11600 + 2 * i for i, run in enumerate(ORDER)}
trails, listeners = {run: [] for run in ORDER}, {}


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


def follow(run, child):
    for line in child.stdout:
        try:
            trails[run].append([float(v) for v in line.split()[:3]])
        except ValueError:
            pass


def watch():
    while True:
        for run, port in PORTS.items():
            child = listeners.get(run)
            if (child is None or child.poll() is not None) and not os.path.exists(track(run)) and is_open(port):
                env = dict(os.environ, ROS_MASTER_URI="http://127.0.0.1:%d" % port)
                child = subprocess.Popen([sys.executable, __file__, "--listen", str(port)], env=env, text=True,
                                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                listeners[run] = child
                threading.Thread(target=follow, args=(run, child), daemon=True).start()
        time.sleep(3)


def folder(run):
    return os.path.join(HERE, "%s_%d" % run, "seed_%d" % run[1])


def track(run):
    return os.path.join(folder(run), "track.csv")


def rows(path):
    try:
        with open(path) as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def describe(run):
    state, way, goals, _ = look("%s_%d" % run)
    trail, seconds, tilt = trails[run], None, None
    full = rows(track(run))
    if full:
        trail = [[round(float(r["robot_x"]), 2), round(float(r["robot_y"]), 2), math.radians(float(r["robot_yaw"]))]
                 for r in full[::5] + full[-1:]]
        seconds = round(float(full[-1]["time"]) - float(full[0]["time"]))
        tilt = round(max(float(r["tilt"]) for r in full), 1)
    try:
        with open(os.path.join(HERE, "%s_%d.log" % run), errors="replace") as f:
            text = f.read()
    except OSError:
        text = ""
    errors = {}
    for n, e in re.findall(r"victim (\d) at .*?horizontal error ([\d.]+) m", text):
        errors[int(n)] = float(e)       # the last report counts
    victims = [{"x": float(r["x"]), "y": float(r["y"]), "error": errors.get(int(r["victim"]))}
               for r in rows(os.path.join(folder(run), "victims_truth.csv"))]
    return {"model": run[0], "place": run[1], "state": state, "way": way, "goals": goals, "trail": trail,
            "seconds": seconds, "tilt": tilt, "victims": victims, "live": not full and bool(trail)}


class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/data":
            body, kind = json.dumps({
                "time": time.strftime("%H:%M:%S"), "stopped": os.path.exists(os.path.join(HERE, "durdu")),
                "runs": [describe(r) for r in ORDER],
                "computer": [[r["time"], int(r["idle_cpu"]), int(r["free_memory"])]
                             for r in rows(os.path.join(HERE, "kaynak.csv")) if r["free_memory"]]}).encode(), "application/json"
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
    if sys.argv[1:2] == ["--listen"]:
        listen(int(sys.argv[2]))
    else:
        threading.Thread(target=watch, daemon=True).start()
        print("http://127.0.0.1:8020", flush=True)
        http.server.ThreadingHTTPServer(("127.0.0.1", 8020), Page).serve_forever()
