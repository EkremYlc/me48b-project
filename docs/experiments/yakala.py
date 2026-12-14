#!/usr/bin/env python3
"""Saves both costmaps, the plans, the low laser and the pose when move_base gets stuck or the robot drives onto something (tilt > 2 degrees):  python3 yakala.py OUT_FOLDER"""
import sys
import numpy as np, rospy, tf2_ros
from geometry_msgs.msg import PolygonStamped
from map_msgs.msg import OccupancyGridUpdate
from nav_msgs.msg import OccupancyGrid, Odometry, Path
from rosgraph_msgs.msg import Log
from sensor_msgs.msg import LaserScan
keep, count, last = {}, {"empty": 0, "nopath": 0, "turn": 0, "tilt": 0}, [0]
def grid(name):
    def f(m): keep[name] = [np.array(m.data, np.int16).reshape(m.info.height, m.info.width), m.info.resolution, m.info.origin.position.x, m.info.origin.position.y]
    return f
def update(name):
    def f(m):
        if name in keep and m.y + m.height <= keep[name][0].shape[0] and m.x + m.width <= keep[name][0].shape[1]:
            keep[name][0][m.y:m.y + m.height, m.x:m.x + m.width] = np.array(m.data, np.int16).reshape(m.height, m.width)
    return f
def path(name): return lambda m: keep.__setitem__(name, np.array([(p.pose.position.x, p.pose.position.y) for p in m.poses]))
def pose(frame):
    t = tf.lookup_transform(frame, "base_link", rospy.Time(0)).transform
    return [t.translation.x, t.translation.y, 2 * np.arctan2(t.rotation.z, t.rotation.w)]
def log(m):
    kind = "empty" if "empty transformed plan" in m.msg else "nopath" if "failed to produce path" in m.msg else "turn" if "Rotation cmd in collision" in m.msg else None
    if not kind: return
    count[kind] += 1
    if count[kind] in (3, 60, 110) or (kind == "turn" and count[kind] % 40 == 3): save(kind)
def scan(m): keep["scan_low"] = np.array(m.ranges); keep["scan_low_angles"] = np.array([m.angle_min, m.angle_increment])
def truth(m):      # evaluation only (K-018)
    q, p = m.pose.pose.orientation, m.pose.pose.position
    if 1 - 2 * (q.x ** 2 + q.y ** 2) < np.cos(np.radians(2)) and rospy.Time.now().to_sec() > 10 and rospy.Time.now().to_sec() - last[0] > 5:
        last[0] = rospy.Time.now().to_sec(); count["tilt"] += 1
        if count["tilt"] <= 5: keep["true_pose"] = np.array([p.x, p.y, 2 * np.arctan2(q.z, q.w)]); save("tilt")
def save(kind):
    out = {k: (v if isinstance(v, np.ndarray) else v[0]) for k, v in keep.items()}
    out.update({k + "_info": v[1:] for k, v in keep.items() if isinstance(v, list)})
    np.savez_compressed("%s/%s_%d.npz" % (sys.argv[1], kind, count[kind]), map_pose=pose("map"), odom_pose=pose("odom"), time=rospy.Time.now().to_sec(), **out)
    print("saved", kind, count[kind], flush=True)
rospy.init_node("me48b_capture"); tf = tf2_ros.Buffer(); tf2_ros.TransformListener(tf)
for g in ("global", "local"):
    rospy.Subscriber("/move_base/%s_costmap/costmap" % g, OccupancyGrid, grid(g)); rospy.Subscriber("/move_base/%s_costmap/costmap_updates" % g, OccupancyGridUpdate, update(g))
rospy.Subscriber("/map", OccupancyGrid, grid("map"))
rospy.Subscriber("/move_base/NavfnROS/plan", Path, path("plan")); rospy.Subscriber("/move_base/GlobalPlanner/plan", Path, path("plan")); rospy.Subscriber("/move_base/DWAPlannerROS/global_plan", Path, path("dwa_plan"))
rospy.Subscriber("/front/scan_low", LaserScan, scan); rospy.Subscriber("/ground_truth/odom", Odometry, truth, queue_size=1)
rospy.Subscriber("/rosout", Log, log, queue_size=200); rospy.spin()
