import sys,glob,os,numpy as np,rospy
from nav_msgs.msg import OccupancyGrid
from PIL import Image
rospy.init_node('me48b_map_picture',anonymous=True,disable_signals=True)
m=rospy.wait_for_message('/map',OccupancyGrid,timeout=10)
d=sorted(glob.glob(sys.argv[1]+'/seed_*'))[-1]
g=np.array(m.data,dtype=np.int16).reshape(m.info.height,m.info.width)
img=np.full(g.shape,205,np.uint8); img[(g>=0)&(g<25)]=254; img[g>65]=0      # like map_saver
Image.fromarray(img[::-1]).save(d+'/map.pgm')
open(d+'/map.yaml','w').write('image: map.pgm\nresolution: %.6f\norigin: [%.6f, %.6f, 0.0]\nnegate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.196\n'%(m.info.resolution,m.info.origin.position.x,m.info.origin.position.y))
