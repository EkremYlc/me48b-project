import rospy,math,sys,numpy as np,csv,os
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan
from visualization_msgs.msg import MarkerArray
from gazebo_msgs.srv import GetModelState
rospy.init_node('drive');pub=rospy.Publisher('/cmd_vel',Twist,queue_size=1);st={}
rospy.Subscriber('/victims',MarkerArray,lambda m:st.__setitem__('v',m));rospy.Subscriber('/odometry/filtered',Odometry,lambda m:st.__setitem__('o',m.pose.pose))
gs=rospy.ServiceProxy('/gazebo/get_model_state',GetModelState)
t=list(csv.DictReader(open(os.path.expanduser('~/me48b_results/victims_truth.csv'))))[0];T=np.array([float(t[k]) for k in 'xyz'])
yaw=lambda q:math.atan2(2*(q.w*q.z+q.x*q.y),1-2*(q.y**2+q.z**2))
def rep(n):
    g=gs('husky','world').pose;o=st['o'];v=st.get('v');print('%-14s robot true (%.2f %.2f %4.0f) odom (%.2f %.2f %4.0f)'%(n,g.position.x,g.position.y,math.degrees(yaw(g.orientation)),o.position.x,o.position.y,math.degrees(yaw(o.orientation))),end=' | ')
    if v: p=v.markers[0].pose.position;e=np.array([p.x,p.y,p.z])-T;print('victim (%.2f %.2f %.2f) error xy %.3f m z %.3f'%(p.x,p.y,p.z,np.hypot(*e[:2]),e[2]),len(v.markers)//2,'victim(s)')
    else: print('no victim yet')
def go(v,w,s):
    c=Twist();c.linear.x=v;c.angular.z=w;e=rospy.Time.now()+rospy.Duration(s);r=rospy.Rate(20)
    while rospy.Time.now()<e: pub.publish(c);r.sleep()
    pub.publish(Twist());rospy.sleep(1)
rospy.sleep(3);print('truth',T)
s=rospy.wait_for_message('/front/scan',LaserScan);g=gs('husky','world').pose.position
a=s.angle_min+np.arange(len(s.ranges))*s.angle_increment;r=np.array(s.ranges);x=g.x+.337+r*np.cos(a);y=g.y+r*np.sin(a)
n=(np.hypot(x-T[0],y-T[1])<1.0)&(abs(y)<1.45);print('LiDAR points on the victim, not the wall:',n.sum())
rep('start');go(.5,0,3);rep('driven 1.5 m');go(.5,-.1,1.5);go(.5,.1,1.5);rep('driven 3 m')
os.system('python %s/cap.py %s/gz/victim.png'%(sys.argv[1],sys.argv[1]))
go(0,.6,10.5);rep('full turn');go(-.5,0,3);rep('back 1.5 m')
