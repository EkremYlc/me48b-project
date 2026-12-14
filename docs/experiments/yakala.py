#!/usr/bin/env python3
"""Saves both costmaps, the plans and the pose when move_base gets stuck:  python3 yakala.py OUT_FOLDER"""
import sys
import numpy as np, rospy, tf2_ros
from geometry_msgs.msg import PolygonStamped
from map_msgs.msg import OccupancyGridUpdate
from nav_msgs.msg import OccupancyGrid, Path
from rosgraph_msgs.msg import Log
keep, count, done = {}, {"empty": 0, "nopath": 0}, {"empty": 0, "nopath": 0}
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
    kind = "empty" if "empty transformed plan" in m.msg else "nopath" if "failed to produce path" in m.msg else None
    if not kind: return
    count[kind] += 1
    if count[kind] in (3, 60, 110):
        out = {k: (v if isinstance(v, np.ndarray) else v[0]) for k, v in keep.items()}
        out.update({k + "_info": v[1:] for k, v in keep.items() if isinstance(v, list)})
        np.savez_compressed("%s/%s_%d.npz" % (sys.argv[1], kind, count[kind]), map_pose=pose("map"), odom_pose=pose("odom"), time=rospy.Time.now().to_sec(), **out)
        print("saved", kind, count[kind], flush=True)
rospy.init_node("me48b_capture"); tf = tf2_ros.Buffer(); tf2_ros.TransformListener(tf)
for g in ("global", "local"):
    rospy.Subscriber("/move_base/%s_costmap/costmap" % g, OccupancyGrid, grid(g)); rospy.Subscriber("/move_base/%s_costmap/costmap_updates" % g, OccupancyGridUpdate, update(g))
rospy.Subscriber("/map", OccupancyGrid, grid("map"))
rospy.Subscriber("/move_base/NavfnROS/plan", Path, path("plan")); rospy.Subscriber("/move_base/GlobalPlanner/plan", Path, path("plan")); rospy.Subscriber("/move_base/DWAPlannerROS/global_plan", Path, path("dwa_plan"))
rospy.Subscriber("/rosout", Log, log, queue_size=200); rospy.spin()
