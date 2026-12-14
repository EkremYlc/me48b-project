#!/usr/bin/env python3
"""State of every run in the given folders as one line of JSON, from the logs of run_victim_experiment:
    python3 docs/experiments/pano/sinav_ozet.py FOLDER ..."""
import glob, json, os, re, sys
out = []
for folder in sys.argv[1:]:
    for p in sorted(glob.glob(folder + "/*_*.log")):
        t = open(p, errors="replace").read(); d = p[:-4]
        m, times = re.findall(r"mission at \d+ s: (\w+)", t), re.findall(r"^(\d+) s: victim", t, re.M)
        end = re.findall(r"^end: victim (\d+) at", t, re.M) or re.findall(r"^%s s: victim (\d+) at" % (times[-1] if times else "x"), t, re.M)
        n = len(re.findall(r"^victim \d+: x", t, re.M)) or 5
        state = "eve döndü" if "DONE" in m else "dönemedi" if "FAILED" in m else "yarıda kaldı" if "== done" in t or "Error" in t else \
            "dönüyor" if "RETURN" in m else "keşfediyor" if m else "başlıyor"
        out.append(dict(yer=int(d.rsplit("_", 1)[1]), ayar=os.path.basename(d).rsplit("_", 1)[0], durum=state, bulunan=len(set(end)), kisi=n,
                        sure=int(times[-1]) if times else 0))
print(json.dumps(out, ensure_ascii=False))
