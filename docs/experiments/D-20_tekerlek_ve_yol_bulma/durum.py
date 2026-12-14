#!/usr/bin/env python3
"""Live table of D-20, every 5 s; Ctrl+C leaves it (the experiment goes on).  python3 durum.py [once]"""
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = {"yeni": "yeni tekerlek", "eski": "eski tekerlek"}


def look(name):
    """state, distance driven (m), goals reached, victims found"""
    try:
        with open(os.path.join(HERE, name + ".log"), errors="replace") as f:
            text = f.read()
    except FileNotFoundError:
        return "sırada", "", "", ""
    goals = text.count("Goal reached")
    way = re.findall(r"^(\d+) m: victim", text, re.M)
    found = set(re.findall(r"victim (\d) at", text))
    trouble = re.findall(r"(?:RuntimeError|Error): (.*)", text)
    if "== done" in text:
        if goals >= 2 and not trouble:
            state = "TAMAM"
        elif "leans" in text:
            state = "ÇARPTI / YATTI"
        else:
            state = "YARIDA KALDI"
    else:
        state = "dönüyor" if goals else ("gidiyor" if "start: victim" in text else "açılıyor")
    return state, (way[-1] + " m") if way else "", "%d / 2" % goals, "%d / 3" % len(found)


def table():
    print("D-20  %s     (çıkmak için Ctrl+C, deney durmaz)\n" % time.strftime("%H:%M:%S"))
    print("%-15s %-10s %-16s %-8s %-7s %s" % ("model", "yerleşim", "durum", "yol", "hedef", "kazazede"))
    for model, label in MODELS.items():
        rows = [look("%s_%d" % (model, n)) for n in range(1, 6)]
        for n, row in enumerate(rows, 1):
            print("%-15s %-10d %-16s %-8s %-7s %s" % ((label, n) + row))
        print("%-15s tamamlanan: %d / 5\n" % ("", sum(r[0] == "TAMAM" for r in rows)))
    try:
        with open(os.path.join(HERE, "kaynak.csv")) as f:
            last = f.readlines()[-1].strip().split(",")
        print("Mac: boş işlemci %%%s, boş bellek %%%s, açık simülasyon %s" % tuple(last[1:4]))
    except (OSError, IndexError, TypeError):
        pass
    if os.path.exists(os.path.join(HERE, "durdu")):
        print("DENEY DURDURULDU: bilgisayar zorlandı")


def main():
    try:
        while True:
            if "once" not in sys.argv:
                print("\033[2J\033[H", end="")
            table()
            if "once" in sys.argv:
                break
            time.sleep(5)
    except KeyboardInterrupt:
        print()

if __name__ == "__main__":
    main()
