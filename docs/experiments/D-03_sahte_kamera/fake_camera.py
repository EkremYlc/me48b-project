import sys,math,numpy as np,cv2,rospy,tf2_ros,xml.etree.ElementTree as ET
from sensor_msgs.msg import Image,CameraInfo
from geometry_msgs.msg import TransformStamped
from tf.transformations import quaternion_from_matrix
m=sys.argv[1]+'/me48b_worlds/models/victim_box_0/meshes/';ns={'c':'http://www.collada.org/2005/11/COLLADASchema'}
t=ET.parse(m+'tags.dae');A={e.get('id'):np.array(e.text.split(),float) for e in t.iterfind('.//c:float_array',ns)}
P=A['tags-pos-a'].reshape(-1,3);N=A['tags-nrm-a'].reshape(-1,3);U=A['tags-uv-a'].reshape(-1,2);tex=cv2.imread(m+'tags.png',0);H,W=tex.shape
BX,BY,BYAW=7.0,-1.2,2.5
c,s=math.cos(BYAW),math.sin(BYAW);Rb=np.array([[c,-s,0],[s,c,0],[0,0,1]]);P=P@Rb.T+[BX,BY,0];N=N@Rb.T
f=320/math.tan(math.pi/6);SS=3;rng=np.random.default_rng(0)
def cam(x,y,yaw,tilt=.15):
    fw=np.array([math.cos(yaw)*math.cos(tilt),math.sin(yaw)*math.cos(tilt),-math.sin(tilt)]);r=np.array([math.sin(yaw),-math.cos(yaw),0]);M=np.eye(4)
    M[:3,0]=r;M[:3,1]=np.cross(fw,r);M[:3,2]=fw;M[:3,3]=x,y,.57;return M
def render(M):
    out=np.full((480*SS,640*SS),70,np.uint8)
    for q in range(4):
        k=slice(4*q,4*q+4);C=M[:3,3]
        if (N[4*q]@(C-P[4*q]))<=0: continue
        X=(P[k]-C)@M[:3,:3]
        if X[:,2].min()<.1: continue
        px=np.c_[f*X[:,0]/X[:,2]+320,f*X[:,1]/X[:,2]+240]*SS;uv=np.c_[U[k,0]*W,(1-U[k,1])*H]
        T=cv2.getPerspectiveTransform(uv.astype(np.float32),px.astype(np.float32));w=cv2.warpPerspective(tex,T,(640*SS,480*SS),flags=cv2.INTER_AREA)
        k2=np.zeros_like(out);cv2.fillConvexPoly(k2,np.round(px).astype(int),255);out[k2>0]=w[k2>0]
    im=cv2.resize(out,(640,480),interpolation=cv2.INTER_AREA);return np.clip(im+rng.normal(0,1.8,im.shape),0,255).astype(np.uint8)
rospy.init_node('fake_camera');pi=rospy.Publisher('/camera/image_raw',Image,queue_size=2);pc=rospy.Publisher('/camera/camera_info',CameraInfo,queue_size=2);br=tf2_ros.TransformBroadcaster()
while pi.get_num_connections()==0 and not rospy.is_shutdown(): rospy.sleep(.2)
rospy.sleep(1);rate=rospy.Rate(8);n=90
for i in range(n):
    a=i/(n-1);M=cam(5.2*a,.3*math.sin(6*a),-.12+.15*math.sin(9*a)-.15*a);now=rospy.Time.now()
    T=TransformStamped();T.header.stamp=now;T.header.frame_id='odom';T.child_frame_id='camera_optical';T.transform.translation.x,T.transform.translation.y,T.transform.translation.z=M[:3,3]
    T.transform.rotation.x,T.transform.rotation.y,T.transform.rotation.z,T.transform.rotation.w=quaternion_from_matrix(M);br.sendTransform(T)
    g=render(M);im=Image(height=480,width=640,encoding='rgb8',step=1920,data=np.repeat(g[:,:,None],3,2).tobytes());im.header.stamp=now;im.header.frame_id='camera_optical'
    ci=CameraInfo(height=480,width=640,distortion_model='plumb_bob',D=[0]*5,K=[f,0,320,0,f,240,0,0,1],R=[1,0,0,0,1,0,0,0,1],P=[f,0,320,0,0,f,240,0,0,0,1,0]);ci.header=im.header
    pi.publish(im);pc.publish(ci);rate.sleep()
rospy.sleep(1);print('TRUE box center:',BX,BY,.15)
