# On-the-spot turns: how much of the commanded turn rate the robot really reaches, and how far it creeps unseen by odometry
import csv,glob,math,sys
from collections import defaultdict
G=defaultdict(lambda:[0,0,0,0,0,0])
fs=[f for a in sys.argv[2:] for f in glob.glob(a,recursive=True)]
W=float(sys.argv[1])
for f in fs:
    R=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(open(f))]
    i=0
    while i<len(R):
        j=i
        while j+1<len(R) and abs(R[j+1]['cmd_forward'])<.02 and abs(R[j+1]['cmd_turn']-R[i]['cmd_turn'])<.06 and abs(R[i]['cmd_forward'])<.02 and R[j+1]['time']-R[i]['time']<=W: j+=1
        a,b=R[i],R[j]; T=b['time']-a['time']
        if T>=W*.9 and abs(a['cmd_turn'])>.1:
            # skip first 0.4 s? keep simple: whole window
            d=(b['robot_yaw']-a['robot_yaw']+180)%360-180
            w=sum(abs(q['cmd_turn']) for q in R[i:j+1])/(j-i+1)
            dx=b['robot_x']-a['robot_x'];dy=b['robot_y']-a['robot_y']
            ox=b['odom_x']-a['odom_x'];oy=b['odom_y']-a['odom_y']
            g=G[min(5,int(w*10+.0))/10]; g[0]+=1; g[1]+=T
            g[2]+=math.radians(d)*(1 if a['cmd_turn']>0 else -1); g[3]+=w*T
            g[4]+=math.hypot(dx,dy); g[5]+=math.hypot(dx-ox,dy-oy)
            i=j
        else: i+=1
print(len(fs),"files, window",W)
for k in sorted(G):
    n,T,t,c,m,u=G[k]; print("cmd %.1f-%.1f rad/s: n %3d  %.0f s  reached %3.0f%%  creep %.3f m/s  unseen by odometry %.3f m/s"%(k,k+.1,n,T,100*t/c,m/T,u/T))
