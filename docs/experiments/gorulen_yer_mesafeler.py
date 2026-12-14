"""gorulen_yer.py for D-41 with two reading distances: 7 m (read at every angle in D-04) and 10 m (the farthest):  python3 docs/experiments/gorulen_yer_mesafeler.py"""
import sys,csv,glob,numpy as np
sys.path.insert(0,"docs/experiments"); import gorulen_yer as g
c=g.load_config("me48b_mission/config/victim_areas_mine.yaml")
def tr(p):
    t=np.array([[float(r[k]) for k in ("time","robot_x","robot_y","robot_yaw")] for r in csv.DictReader(open(p))]); k,l=[],-9
    for i,v in enumerate(t[:,0]):
        if v-l>=.19: k.append(i); l=v
    return t[k]
sp=g.places(c,300); 
for v in ("hazir","kisa"):
    for near,far in ((1.8,7),(1.4,10)):
        g.NEAR,g.FAR=near,far; q=[]
        for p in sorted(glob.glob("docs/experiments/D-41_maden/%s_*/seed_*/track.csv"%v)):
            t=tr(p); q.append(100*np.mean([g.in_view(t,s,c)<.6 for s in sp]))
        print(v,far,"mean %.1f%%"%np.mean(q),["%.1f"%x for x in q],flush=True)
