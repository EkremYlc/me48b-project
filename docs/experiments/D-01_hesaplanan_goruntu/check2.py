import sys,cv2,numpy as np,yaml,runpy,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv=['x',sys.argv[1]]; g=runpy.run_path(sys.argv[1].replace('view.png','check.py'))
view=g['view'];f=320/np.tan(np.pi/6)
from pupil_apriltags import Detector
D=Detector(families='tag36h11',quad_decimate=1.0,quad_sigma=0,refine_edges=1)
L={t['id']:t for t in yaml.safe_load(open('me48b_mission/config/apriltag_tags.yaml'))['tag_bundles'][0]['layout']}
def rot(w,x,y,z): return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
rng=np.random.default_rng(0);K=np.array([[f,0,320],[0,f,240],[0,0,1]])
print('dist ang  tags  found/20  mean err  max err')
for d in (2,3,5,6,7,8,10):
  for a in (0,20,45):
    base=view(d,np.radians(a),.6).astype(float)/255; errs=[];ids=set()
    for _ in range(20):
      im=(np.clip(base+rng.normal(0,.007,base.shape),0,1)*255).astype(np.uint8)
      O,I=[],[]
      for t in D.detect(im):
        if t.tag_id not in L: continue
        b=L[t.tag_id];ids.add(t.tag_id);R=rot(b['qw'],b['qx'],b['qy'],b['qz']);s=b['size']/2
        for (ox,oy),(tx,ty) in zip([(-s,-s),(s,-s),(s,s),(-s,s)],[(-1,1),(1,1),(1,-1),(-1,-1)]):
          O.append(R@[ox,oy,0]+[b['x'],b['y'],b['z']]); q=t.homography@[tx,ty,1]; I.append(q[:2]/q[2])
      if O:
        ok,rv,tv=cv2.solvePnP(np.array(O),np.array(I),K,None)
        errs.append(np.linalg.norm(tv.ravel()-[0,0,np.hypot(d,.45)]))
    print(f"{d:3} {a:4}  {sorted(ids)!s:7} {len(errs):3}/20  "+(f"{np.mean(errs):.3f} m  {np.max(errs):.3f} m" if errs else '-'))
