# Which of the victims come into view? Run from the root of the repository. Straight pieces between the corners, both ways.
import sys,yaml,math
sys.path.insert(0,'me48b_mission/scripts')
import tour_route as t
from victim_placement import place, footprint
c=yaml.safe_load(open('me48b_mission/config/victim_areas_test_tunnel.yaml'))
def hidden(a,b,others):
    for k in range(101):
        x=a[0]+(b[0]-a[0])*k/100;y=a[1]+(b[1]-a[1])*k/100
        if x<9 and y>1.5 or any(math.hypot(x-o['x'],y-o['y'])<o['radius'] for o in c['obstacles']) or any(f[0]<x<f[1] and f[2]<y<f[3] for f in others): return True
def seen(k,v,o):
    n=0
    for (ax,ay),(bx,by) in zip(k,k[1:]):
        L=math.hypot(bx-ax,by-ay); h=math.atan2(by-ay,bx-ax)
        for i in range(int(L/.1)+1):
            p=(ax+(bx-ax)*i*.1/L,ay+(by-ay)*i*.1/L); a=math.atan2(v[1]-p[1],v[0]-p[0])-h
            if math.hypot(v[0]-p[0],v[1]-p[1])<=5 and abs(math.atan2(math.sin(a),math.cos(a)))<math.radians(27) and not hidden(p,v,o): n+=1
    return n
for s in range(4,14):
    vs=[(x,y,p) for x,y,_,_,p in place(3,c,s)]; k=t.corners(t.plan((0,0),(10.5,11),c,vs,turn=True))
    print(s,[(round(v[0],1),round(v[1],1),seen(k,v,[footprint(*w) for w in vs if w!=v]),seen(k[::-1],v,[footprint(*w) for w in vs if w!=v])) for v in vs])
