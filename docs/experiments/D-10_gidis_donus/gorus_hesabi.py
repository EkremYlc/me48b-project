# Run from the root of the repository: does every victim come into view on the planned route?
import sys,yaml,math
R='me48b_mission/'
sys.path.insert(0,R+'scripts')
import tour_route as t
from victim_placement import place, footprint
c=yaml.safe_load(open(R+'config/victim_areas_test_tunnel.yaml'));g=(10.5,11.0)
def hidden(a,b,others):
    for k in range(201):
        x=a[0]+(b[0]-a[0])*k/200;y=a[1]+(b[1]-a[1])*k/200
        if x<9 and y>1.5: return True
        if any(math.hypot(x-o['x'],y-o['y'])<o['radius'] for o in c['obstacles']): return True
        if any(f[0]<x<f[1] and f[2]<y<f[3] for f in others): return True
def seen(p,v,o):
    n=0
    for i in range(len(p)-6):
        if math.hypot(v[0]-p[i][0],v[1]-p[i][1])>5: continue
        a=math.atan2(v[1]-p[i][1],v[0]-p[i][0])-math.atan2(p[i+6][1]-p[i][1],p[i+6][0]-p[i][0])
        if abs(math.atan2(math.sin(a),math.cos(a)))<math.radians(27) and not hidden(p[i],v,o): n+=1
    return n
def spin(p,v,o,step):   # full turns every `step` m
    return sum(1 for i in range(0,len(p),int(step*10)) if math.hypot(v[0]-p[i][0],v[1]-p[i][1])<=5 and not hidden(p[i],v,o))
tot=0;miss=dict(go=0,both=0,spin3=0,spin4=0)
for s in range(60):
    vs=[(x,y,p) for x,y,_,_,p in place(3,c,s)]; p=t.plan((0,0),g,c,vs)
    for n,v in enumerate(vs):
        o=[footprint(*w) for w in vs if w!=v]; a,b=seen(p,v,o),seen(p[::-1],v,o); tot+=1
        miss['go']+=a<5; miss['both']+=a<5 and b<5; miss['spin3']+=spin(p,v,o,3)==0; miss['spin4']+=spin(p,v,o,4)==0
        if s in(1,2,3): print('seed',s,'victim',n,'gidis',a,'donus',b,'(x0.1 m)')
print('toplam',tot,'kacan',miss)
