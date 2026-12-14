"""Prints lowest RTF, mean RTF, lowest camera rate (Hz, real time) of the simulations on these ROS master ports."""
import subprocess, sys
ONE = '''
import time, rospy
from rosgraph_msgs.msg import Clock
from sensor_msgs.msg import Image
n = [0]
rospy.init_node("me48b_speed", anonymous=True, disable_signals=True)
rospy.Subscriber("/camera/image_raw", Image, lambda m: n.__setitem__(0, n[0] + 1), queue_size=5)
clock = lambda: rospy.wait_for_message("/clock", Clock, 10).clock.to_sec()
a, t, k = clock(), time.time(), n[0]
time.sleep(15)
b, e = clock(), time.time()
print("%.3f %.2f" % ((b - a) / (e - t), (n[0] - k) / (e - t)))
'''
import os
runs = [subprocess.Popen([sys.executable, "-c", ONE], stdout=subprocess.PIPE, text=True,
                         env=dict(os.environ, ROS_MASTER_URI="http://127.0.0.1:" + p)) for p in sys.argv[1:]]
got = [tuple(map(float, (r.communicate()[0].split() or [0, 0])[-2:])) for r in runs]
print("%.2f,%.2f,%.1f" % (min(g[0] for g in got), sum(g[0] for g in got) / len(got), min(g[1] for g in got)))
