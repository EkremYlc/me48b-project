import numpy as np,cv2
from pupil_apriltags import Detector
z=np.load('yalin_imgs.npz');D=Detector(families='tag36h11',quad_decimate=1.0)
for gain in (1,1.5,2,3,4):
  print('x%-3s'%gain,{k:[t.tag_id for t in D.detect(np.clip(cv2.cvtColor(z[k],cv2.COLOR_RGB2GRAY)*float(gain),0,255).astype(np.uint8))] for k in z if k!='d3_a0'})
g=cv2.cvtColor(z['d4_a0'],cv2.COLOR_RGB2GRAY);d=4;cx=int(320+554*.6/np.sqrt(d*d-.36));cy=int(240+554*np.tan(np.arctan2(.45,d)-.15))
p=g[cy-13:cy+13,cx-13:cx+13];print('tag white ~',np.percentile(p,90),'black ~',np.percentile(p,10))
