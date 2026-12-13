import sys,cv2,numpy as np,yaml,runpy,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv=['x',sys.argv[1]]; g=runpy.run_path(sys.argv[1].replace('view.png','check.py'))
view=g['view'];f=320/np.tan(np.pi/6)
from pupil_apriltags import Detector
D=Detector(families='tag36h11',quad_decimate=1.0,quad_sigma=0,refine_edges=1)
L={t['id']:t for t in yaml.safe_load(open('me48b_mission/config/apriltag_tags.yaml'))['tag_bundles'][0]['layout']}
def rot(w,x,y,z): return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
rng=np.random.default_rng(0);K=np.array([[f,0,320],[0,f,240],[0,0,1]])

from collections import defaultdict
print('dist ang | bad(>1m)/N  err range of bad | z of bad (camera depth) | single-tag bad')
tot=0
for d in (3,4,5,5.5,6,6.5,7,8):
  for a in (10,30,40,45,50,60):
    base=view(d,np.radians(a),.6).astype(float)/255; bad=[];zs=[];sb=0;n=0
    for _ in range(40):
      im=(np.clip(base+rng.normal(0,.007,base.shape),0,1)*255).astype(np.uint8)
      O,I=[],[]
      for t in D.detect(im):
        if t.tag_id not in L: continue
        b=L[t.tag_id];R=rot(b['qw'],b['qx'],b['qy'],b['qz']);s=b['size']/2;o=[];i=[]
        for (ox,oy),(tx,ty) in zip([(-s,-s),(s,-s),(s,s),(-s,s)],[(-1,1),(1,1),(1,-1),(-1,-1)]):
          o.append(R@[ox,oy,0]+[b['x'],b['y'],b['z']]); q=t.homography@[tx,ty,1]; i.append(q[:2]/q[2])
        O+=o;I+=i
        tr=np.array([0,0,np.hypot(d,.45)])
        _,_,t1=cv2.solvePnP(np.array(o),np.array(i),K,None); sb+=np.linalg.norm(t1.ravel()-tr)>1
      if O:
        n+=1;_,rv,tv=cv2.solvePnP(np.array(O),np.array(I),K,None);e=np.linalg.norm(tv.ravel()-tr)
        if e>1: bad.append(e);zs.append(tv[2,0])
    if bad or sb: print(d,a,'|',f'{len(bad)}/{n}',f'{min(bad):.1f}-{max(bad):.1f} m' if bad else '-','|',f'{min(zs):.1f}..{max(zs):.1f}' if zs else '-','|',sb)
    tot+=len(bad)
print('total bad',tot,'of',8*6*40)
