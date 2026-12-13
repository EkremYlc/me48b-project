# Draws where the victims were. Run from the root of the repository.
import csv
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D = "docs/experiments/D-16_on_yerlesim/"
WALL = [(-2, -1.5), (12, -1.5), (12, 12), (9, 12), (9, 1.5), (-2, 1.5)]
def tunnel(ax):
    ax.add_patch(plt.Polygon(WALL, fc="#f4f1ea", ec="#333333", lw=1.8))
    ax.add_patch(plt.Rectangle((4.6, 0.3), .8, .8, fc="#8a8a8a", ec="none"))
    ax.add_patch(plt.Circle((10, 6), .3, fc="#8a8a8a", ec="none"))
    ax.plot(0, 0, marker=">", ms=9, color="#1f5fa8")
    ax.set(xlim=(-2.5, 12.5), ylim=(-2, 12.5), aspect="equal"); ax.axis("off")
data = {s: [(int(r["victim"]), float(r["x"]), float(r["y"])) for r in csv.DictReader(open(D + "seed_%d/victims_truth.csv" % s))] for s in range(4, 14)}
fig, axes = plt.subplots(2, 5, figsize=(15, 6.8))
for ax, (s, vs) in zip(axes.flat, data.items()):
    tunnel(ax); ax.set_title("Yerleşim %d" % s, fontsize=12)
    for n, x, y in vs:
        ax.plot(x, y, "o", ms=14, color="#d9480f"); ax.text(x, y, str(n), color="white", ha="center", va="center", fontsize=9, weight="bold")
fig.text(.5, .02, "Turuncu daire: kazazede (numarasıyla)    Mavi ok: robotun başlangıcı    Gri kare: kaya yığını    Gri daire: kolon", ha="center", fontsize=12)
fig.subplots_adjust(left=.01, right=.99, top=.94, bottom=.07, wspace=.03, hspace=.12)
fig.savefig(D + "kroki.png", dpi=110)
xs = [(x, y) for v in data.values() for _, x, y in v]
print("birinci kol", sum(x < 9 for x, y in xs), "ikinci kol", sum(x >= 9 for x, y in xs))
print("1. kol alt/ust", sum(x < 9 and y < 0 for x, y in xs), sum(x < 9 and y > 0 for x, y in xs), "2. kol sol/sag", sum(9 <= x < 10.5 for x, y in xs), sum(x >= 10.5 for x, y in xs))
print("1. kol x:", sorted(round(x, 1) for x, y in xs if x < 9)); print("2. kol y:", sorted(round(y, 1) for x, y in xs if x >= 9))
