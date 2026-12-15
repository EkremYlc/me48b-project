import rospy,sys,numpy as np,pickle,time
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
D={}; L=[]
rospy.init_node("kap",anonymous=True)
T=["/front/scan_low","/front/scan_middle","/rear/scan_low","/rear/scan_middle","/rear/scan_high","/front/scan"]
def cb(m,t):
    D[t]=(m.header.stamp.to_sec(),np.array(m.ranges),m.angle_min,m.angle_increment,m.range_max)
def flat(m):
    if len(D)>=7: L.append((dict(D),m.header.stamp.to_sec(),np.array(m.ranges)))
def od(m):
    q=m.pose.pose.orientation; D["pose"]=(m.pose.pose.position.x,m.pose.pose.position.y,2*np.arctan2(q.z,q.w),m.pose.pose.position.z,2*np.arcsin(q.w*q.y-q.z*q.x)/2)
for t in T: rospy.Subscriber(t,LaserScan,cb,t,queue_size=1)
rospy.Subscriber("/ground_truth/odom",Odometry,od,queue_size=1); rospy.Subscriber("/front/scan_flat",LaserScan,flat,queue_size=5)
end=time.time()+float(sys.argv[2])
while time.time()<end:
    time.sleep(20); pickle.dump(list(L),open(sys.argv[1]+".tmp","wb")); import os; os.replace(sys.argv[1]+".tmp",sys.argv[1]); print(len(L),flush=True)
