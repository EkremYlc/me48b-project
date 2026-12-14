"""How much of the floor the camera saw (from the true path and the final map), meters driven and time spent turning, per run:
    python3 docs/experiments/kamera_payi.py FOLDER ..."""
import sys,os,glob,csv,math,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../me48b_mission/scripts")); import view_planner as vp
for d in sys.argv[1:]:
    for p in sorted(glob.glob(d+"/*_*/seed_*/")):
        T=[[float(r[k]) for k in ("time","robot_x","robot_y","robot_yaw","cmd_forward","cmd_turn")] for r in csv.DictReader(open(p+"track.csv"))]
        m=np.load(p+"map.npz"); P=vp.ViewPlanner(); P.set_map(m["cells"],float(m["resolution"]),tuple(m["origin"][:2]))
        dist=turn=turnt=still=0; last=T[0]; t0=T[0][0]; nl=-1
        for r in T:
            if r[0]-nl>=.2:
                nl=r[0]; a=math.radians(r[3]); P.look((r[1]+.4*math.cos(a),r[2]+.4*math.sin(a),a))
            dt=r[0]-last[0]; s=math.hypot(r[1]-last[1],r[2]-last[2]); dist+=s; turn+=abs((r[3]-last[3]+180)%360-180)
            if abs(r[4])<.05 and abs(r[5])>.05: turnt+=dt
            if abs(r[4])<.05 and abs(r[5])<.05: still+=dt
            last=r
        print(p.split("/")[-3],"camera %.0f%%  %.0f m  turned %.0f deg, %.0f s turning on the spot, %.0f s standing, total %.0f s"%(100*P.seen_part(),dist,turn,turnt,still,T[-1][0]-t0))
