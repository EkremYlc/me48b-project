#!/usr/bin/env python3
"""D-18: does the Husky really turn on the spot as fast as it is told? Needs a running sim.launch.

Every speed, left and right, several times, in mixed order. Before each measurement the robot is put back to the start.
    python3 donus_hizi.py OUT.csv [PAUSE]
With PAUSE the robot first drives 2 m straight (0.4 m/s), waits PAUSE seconds and then turns.
"""
import csv
import math
import random
import sys

import rospy
from gazebo_msgs.msg import ModelState
from gazebo_msgs.srv import SetModelState
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

SPEEDS = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
REPEATS = 3
TURN = 5.0      # s of turning
START = 1.0     # s left out at the beginning: speeding up

now = {}


def keep(name):
    def callback(msg):
        q, p = msg.pose.pose.orientation, msg.pose.pose.position
        now[name] = (p.x, p.y, math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y ** 2 + q.z ** 2)))
    return callback


def turn(speed, seconds, publisher, rate, forward=0.0):
    """Sends the command and returns the angle turned (added up, so full turns count)."""
    msg = Twist()
    msg.linear.x, msg.angular.z = forward, speed
    total, last, end = 0.0, now["true"][2], rospy.Time.now() + rospy.Duration(seconds)
    while rospy.Time.now() < end and not rospy.is_shutdown():
        publisher.publish(msg)
        rate.sleep()
        heading = now["true"][2]
        total += math.atan2(math.sin(heading - last), math.cos(heading - last))
        last = heading
    return total


def main():
    rospy.init_node("me48b_turn_speed_test")
    rospy.Subscriber("/ground_truth/odom", Odometry, keep("true"))
    rospy.Subscriber("/odometry/filtered", Odometry, keep("odom"))
    publisher = rospy.Publisher("/cmd_vel", Twist, queue_size=1)
    rospy.wait_for_service("/gazebo/set_model_state")
    place = rospy.ServiceProxy("/gazebo/set_model_state", SetModelState)
    rate = rospy.Rate(20)
    while len(now) < 2 or publisher.get_num_connections() == 0:
        rate.sleep()

    plan = [(sign * speed, n) for speed in SPEEDS for sign in (1, -1) for n in range(1, REPEATS + 1)]
    random.Random(18).shuffle(plan)
    with open(sys.argv[1], "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("command", "repeat", "time", "rate", "share", "true_shift", "odom_shift", "unseen"))
        for command, n in plan:
            state = ModelState(model_name="husky", reference_frame="world")
            state.pose.position.z, state.pose.orientation.w = 0.15, 1.0
            place(state)
            turn(0.0, 2.0, publisher, rate)
            if len(sys.argv) > 2:
                turn(0.0, 5.0, publisher, rate, forward=0.4)
                if float(sys.argv[2]) > 0:
                    turn(0.0, float(sys.argv[2]), publisher, rate)
            turn(command, START, publisher, rate)
            a, t = dict(now), rospy.Time.now()
            angle = turn(command, TURN - START, publisher, rate)
            b, seconds = dict(now), (rospy.Time.now() - t).to_sec()
            true = (b["true"][0] - a["true"][0], b["true"][1] - a["true"][1])
            # odom may be turned against the world by now: compare the moves in the frame of the robot at the start
            c = a["odom"][2] - a["true"][2]
            dx, dy = b["odom"][0] - a["odom"][0], b["odom"][1] - a["odom"][1]
            odom = (math.cos(c) * dx + math.sin(c) * dy, -math.sin(c) * dx + math.cos(c) * dy)
            row = (command, n, seconds, angle / seconds, angle / seconds / command, math.hypot(*true),
                   math.hypot(*odom), math.hypot(true[0] - odom[0], true[1] - odom[1]))
            out.writerow(["%.3f" % v for v in row])
            f.flush()
            print("command %+.1f  turned %+.2f rad/s (%3.0f%%)  shifted %.2f m, unseen %.2f m" % (
                command, row[3], 100 * row[4], row[5], row[7]), flush=True)
        turn(0.0, 0.5, publisher, rate)


main()
