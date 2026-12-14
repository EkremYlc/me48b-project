# Summary of donus_hizi.csv files:  python3 ozet.py FOLDER...
import csv, statistics as st, sys
from collections import defaultdict
for d in sys.argv[1:]:
    G = defaultdict(list)
    for r in csv.DictReader(open(d + "/donus_hizi.csv")):
        G[abs(float(r["command"]))].append({k: float(v) for k, v in r.items()})
    print(d.split("/")[-1], sum(map(len, G.values())), "measurements")
    for k in sorted(G):
        p = [100 * r["share"] for r in G[k]]
        print("  %.1f rad/s  n %d  share mean %4.0f%%  lowest %4.0f%%  highest %4.0f%%   unseen shift %.2f m" % (
            k, len(p), st.mean(p), min(p), max(p), st.mean(r["unseen"] for r in G[k])))
