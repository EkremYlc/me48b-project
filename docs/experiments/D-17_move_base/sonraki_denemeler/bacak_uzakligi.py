import csv,sys,math,numpy as np
sys.path.insert(0,"me48b_mission/scripts")
from victim_placement import footprint
d=sys.argv[1]; a,b=float(sys.argv[2]),float(sys.argv[3])
P=[footprint(float(r["x"]),float(r["y"]),float(r["person_yaw"])) for r in csv.DictReader(open(d+"/victims_truth.csv"))]
print("people x0 x1 y0 y1",[[round(float(v),2) for v in p] for p in P])
B=[(x,y) for x in np.arange(-.5,.51,.05) for y in (-.33,.33)]+[(x,y) for x in(-.5,.5) for y in np.arange(-.33,.34,.055)]
p=0
for r in csv.DictReader(open(d+"/track.csv")):
    q={k:float(v) for k,v in r.items()}
    if not a<=q['time']<=b or q['time']-p<.5: continue
    p=q['time']; c,s=math.cos(math.radians(q['robot_yaw'])),math.sin(math.radians(q['robot_yaw']))
    best=(9,)
    for bx,by in B:
        x,y=q['robot_x']+c*bx-s*by,q['robot_y']+s*bx+c*by
        for n,(x0,x1,y0,y1) in enumerate(P):
            i=min(x-x0,x1-x,y-y0,y1-y); g=-i if i>0 else math.hypot(max(x0-x,0,x-x1),max(y0-y,0,y-y1))
            if g<best[0]: best=(g,n,round(bx,2),round(by,2))
    print("%.1f true(%.2f,%.2f,%.0f) odom-true(%+.2f,%+.2f,%+.1f) map-true(%+.2f,%+.2f) tilt %.0f cmd %.2f %+.2f gap %.2f person %d body(%.2f,%.2f)"%(p,q['robot_x'],q['robot_y'],q['robot_yaw'],q['odom_x']-q['robot_x'],q['odom_y']-q['robot_y'],q['odom_yaw']-q['robot_yaw'],q['map_x']-q['robot_x'],q['map_y']-q['robot_y'],q['tilt'],q['cmd_forward'],q['cmd_turn'],*best))
