"""Explores with view_planner.py and move_base (docs/decisions.md K-032). Used by mission_manager, which calls `tick`."""
import math
import threading

from actionlib_msgs.msg import GoalStatus
from move_base_msgs.msg import MoveBaseGoal
from nav_msgs.msg import OccupancyGrid
import numpy as np
import rospy
from visualization_msgs.msg import MarkerArray

import view_planner
from view_planner import CELL, FREE, ViewPlanner

CAMERA_AHEAD = 0.4      # m, camera in front of base_link (me48b_extras.urdf.xacro)
GOAL_TIME = 60.0        # s for one goal, plus
TIME_PER_METER = 6.0    # s/m of the way there, then it counts as failed (90 s was too short for 20 m, D-32); tahmin
RETRIES = 3             # how often places that failed get another chance in a row


class OwnExplorer:
    """pose(frame="base_link"): function that returns the (x, y, yaw) of a frame in the map frame, or None."""

    def __init__(self, move_base, pose):
        view_planner.LAMBDA = rospy.get_param("~distance_weight", view_planner.LAMBDA)
        self.planner, self.lock = ViewPlanner(), threading.Lock()
        self.move_base, self.pose = move_base, pose
        self.map, self.people = None, []
        self.sent, self.retries = None, 0
        self.seen = rospy.Publisher("/camera_seen", OccupancyGrid, queue_size=1, latch=True)
        rospy.Subscriber("/map", OccupancyGrid, self.on_map, queue_size=1)
        rospy.Subscriber("/victims", MarkerArray, self.on_victims, queue_size=1)
        rospy.Subscriber("/move_base/local_costmap/costmap", OccupancyGrid, self.on_costmap, queue_size=1)
        rospy.Timer(rospy.Duration(0.2), self.look)

    def on_map(self, msg):
        with self.lock:
            p = msg.info.origin.position
            grid = np.array(msg.data, np.int8).reshape(msg.info.height, msg.info.width)
            self.planner.set_map(grid, msg.info.resolution, (p.x, p.y))
            self.map = msg
            self.publish_seen()

    def on_victims(self, msg):
        self.people = [(m.pose.position.x, m.pose.position.y) for m in msg.markers if m.ns == "victims"]

    def on_costmap(self, msg):
        """The low laser sees legs that are not in the map; a goal needs room to turn beside them too."""
        frame = self.pose(msg.header.frame_id)
        if frame is None:
            return
        info, (fx, fy, turn) = msg.info, frame
        grid = np.array(msg.data, np.int16).reshape(info.height, info.width)
        rows, columns = np.nonzero(grid == 100)     # 100 = obstacle, 99 = robot would touch it
        x = info.origin.position.x + (columns + 0.5) * info.resolution
        y = info.origin.position.y + (rows + 0.5) * info.resolution
        c, s = math.cos(turn), math.sin(turn)
        points = np.column_stack([fx + c * x - s * y, fy + s * x + c * y])
        a, b = info.origin.position.x + info.width * info.resolution / 2, info.origin.position.y + info.height * info.resolution / 2
        mx, my, half = fx + c * a - s * b, fy + s * a + c * b, info.width * info.resolution / 2
        with self.lock:
            self.planner.set_low(points, (mx - half, my - half, mx + half, my + half))

    def look(self, _):
        pose = self.pose()
        if pose and self.map:
            with self.lock:
                self.planner.look((pose[0] + CAMERA_AHEAD * math.cos(pose[2]), pose[1] + CAMERA_AHEAD * math.sin(pose[2]), pose[2]))

    def publish_seen(self):
        """For RViz and the experiments: 0 = floor the camera has seen, 100 = floor it has not, -1 = everything else."""
        p, msg = self.planner, OccupancyGrid()
        msg.header.frame_id, msg.header.stamp = self.map.header.frame_id, rospy.Time.now()
        msg.info.resolution, msg.info.origin = CELL, self.map.info.origin
        msg.info.height, msg.info.width = p.cells.shape
        msg.data = np.where(p.cells != FREE, -1, np.where(p.seen, 0, 100)).astype(int).ravel().tolist()
        self.seen.publish(msg)

    def seen_like(self, shape, resolution, origin):
        """What the camera has seen, on the grid of a map (shape, resolution, origin)."""
        with self.lock:
            p = self.planner
            if p.seen is None:
                return None
            y = ((origin[1] + (np.arange(shape[0]) + 0.5) * resolution - p.origin[1]) / CELL).astype(int)
            x = ((origin[0] + (np.arange(shape[1]) + 0.5) * resolution - p.origin[0]) / CELL).astype(int)
            inside = np.outer((y >= 0) & (y < p.seen.shape[0]), (x >= 0) & (x < p.seen.shape[1]))
            return inside & p.seen[np.ix_(y.clip(0, p.seen.shape[0] - 1), x.clip(0, p.seen.shape[1] - 1))]

    def tick(self):
        """Call about twice a second while exploring. Returns True when nothing is left."""
        pose = self.pose()
        if pose is None or self.map is None:
            return False
        with self.lock:
            if self.planner.goal:
                state = self.move_base.get_state()
                if state == GoalStatus.SUCCEEDED:
                    self.planner.arrived()
                    self.retries = 0
                elif state not in (GoalStatus.PENDING, GoalStatus.ACTIVE):
                    rospy.loginfo("not reached: (%.1f, %.1f)", *self.planner.goal[:2])
                    self.planner.gave_up()
                elif rospy.Time.now().to_sec() - self.sent > GOAL_TIME + TIME_PER_METER * self.planner.goal_way:
                    rospy.loginfo("too slow: (%.1f, %.1f)", *self.planner.goal[:2])
                    self.planner.gave_up()
                elif self.planner.still_good():
                    return False
            goal = self.planner.next_goal(pose, self.people)
            if goal is None and self.retries < RETRIES and self.planner.forget_failures():
                self.retries += 1
                goal = self.planner.next_goal(pose, self.people)
            if goal is None:
                rospy.loginfo("nothing left to look at; camera has seen %.0f %% of the known floor", 100 * self.planner.seen_part())
                return True
            rospy.loginfo("goal (%.1f, %.1f, %.0f deg), %.1f %s", goal[0], goal[1], math.degrees(goal[2]), self.planner.goal_area,
                          "m2 of new floor" if self.planner.targets is None else "m of wall")
        self.send(goal)
        return False

    def send(self, goal):
        msg = MoveBaseGoal()
        msg.target_pose.header.frame_id, msg.target_pose.header.stamp = "map", rospy.Time.now()
        msg.target_pose.pose.position.x, msg.target_pose.pose.position.y = goal[:2]
        msg.target_pose.pose.orientation.z, msg.target_pose.pose.orientation.w = math.sin(goal[2] / 2), math.cos(goal[2] / 2)
        self.sent = rospy.Time.now().to_sec()
        self.move_base.send_goal(msg)
