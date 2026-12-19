#!/usr/bin/env python3
"""Contact test for duvar_temasi.py (D-51): drive the Husky into the mine walls on purpose and log the true pose and Gazebo's own
contacts. Usage (sim.launch with the mission robot must be running): python3 contact_test.py OUT_DIR"""
import math
import os
import subprocess
import sys
import threading
import time

import rospy
from gazebo_msgs.msg import ModelState
from gazebo_msgs.srv import SetModelState
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
# name, start x, y, yaw (deg), forward speed (m/s), seconds; the walls were found with duvar_temasi.py from (0, 0)
TESTS = [("front_0", 0.0, 0.0, 0, 0.2, 16), ("back_0", 0.0, 0.0, 0, -0.2, 16), ("front_90", 0.0, 0.0, 90, 0.2, 10),
         ("front_45", 0.0, 0.0, 45, 0.2, 10), ("back_270", 0.0, 0.0, 90, -0.2, 12)]

pose = [None]
cmd = [0.0]


def on_odom(m):
    q = m.pose.pose.orientation
    yaw = math.degrees(math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z)))
    pose[0] = (m.header.stamp.to_sec(), m.pose.pose.position.x, m.pose.pose.position.y, m.pose.pose.position.z, yaw)


rospy.init_node("me48b_contact_test")
rospy.Subscriber("/ground_truth/odom", Odometry, on_odom)
pub = rospy.Publisher("/cmd_vel", Twist, queue_size=1)
rospy.wait_for_service("/gazebo/set_model_state")
set_state = rospy.ServiceProxy("/gazebo/set_model_state", SetModelState)

# Gazebo's contacts, 20 per second, as text; parsed afterwards
contacts = subprocess.Popen(["gz", "topic", "-e", "/gazebo/mine_dark/physics/contacts", "-z", "20"],
                            stdout=open(os.path.join(OUT, "contacts.txt"), "w"), stderr=subprocess.STDOUT)

track = open(os.path.join(OUT, "track.csv"), "w")
track.write("test,time,robot_x,robot_y,robot_z,robot_yaw,cmd_forward,cmd_turn\n")
current = [""]


def log():
    r = rospy.Rate(20)
    while not rospy.is_shutdown():
        if pose[0] and current[0]:
            t, x, y, z, yaw = pose[0]
            track.write("%s,%.3f,%.4f,%.4f,%.4f,%.3f,%.3f,0\n" % (current[0], t, x, y, z, yaw, cmd[0]))
        r.sleep()


threading.Thread(target=log, daemon=True).start()
for name, x, y, yaw, speed, seconds in TESTS:
    s = ModelState()
    s.model_name = "husky"
    s.pose.position.x, s.pose.position.y, s.pose.position.z = x, y, 0.15
    s.pose.orientation.z, s.pose.orientation.w = math.sin(math.radians(yaw) / 2), math.cos(math.radians(yaw) / 2)
    pub.publish(Twist())
    set_state(s)
    time.sleep(3.0)
    current[0] = name
    t_end = time.time() + seconds
    tw = Twist()
    tw.linear.x = speed
    while time.time() < t_end and not rospy.is_shutdown():
        cmd[0] = speed
        pub.publish(tw)
        time.sleep(0.1)
    cmd[0] = 0.0
    pub.publish(Twist())
    time.sleep(1.0)
    current[0] = ""
    print("done", name, pose[0], flush=True)
contacts.terminate()
track.close()
