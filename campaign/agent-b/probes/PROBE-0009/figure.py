"""Agent B · PROBE-0009 · figure.svg from a score file.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Mean spin of the particles in each of the six reachable three-record cells.  Blue dot = held reading with +/- 2
standard errors; orange tick = candidate forecast (three linked records); grey tick = the rival that uses the fifth
and sixth records alone.  Cells are grouped by route; "exchanged" means flights 2 and 3 were exchanged.
"""
import json, math, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0009"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
score = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
cs = score["conditional_spin"]
cells = list(cs)
names = ["A", "A exchanged", "B", "B exchanged", "C", "C exchanged"]
fig, ax = plt.subplots(figsize=(8.6, 4.4), gridspec_kw={"left": 0.09, "right": 0.98, "top": 0.78, "bottom": 0.17})
fig.patch.set_facecolor("#ffffff")
xs = [0, 1, 2.6, 3.6, 5.2, 6.2]
for x, c in zip(xs, cells):
    v = cs[c]
    se = math.sqrt(max(1e-12, 0.98 - v["observed"] ** 2) / max(1, v["particles"] * 0.98))
    ax.plot([x - 0.32, x + 0.32], [v["last_two_records"]] * 2, color=MUTED, lw=2.5, solid_capstyle="round", zorder=2)
    ax.plot([x - 0.32, x + 0.32], [v["candidate"]] * 2, color=ORANGE, lw=2.5, solid_capstyle="round", zorder=3)
    ax.plot([x, x], [v["observed"] - 2 * se, v["observed"] + 2 * se], color=BLUE, lw=2, zorder=4)
    ax.plot([x], [v["observed"]], "o", ms=7.5, mfc=BLUE, mec="#ffffff", mew=1.5, zorder=5)
    ax.text(x, -0.118, "n = %s" % format(v["particles"], ","), transform=ax.get_xaxis_transform(), ha="center", va="top", color=INK2, fontsize=7.5)
ax.set_xticks(xs)
ax.set_xticklabels(names, color=INK)
ax.set_ylabel("mean spin along +X in the cell", color=INK2)
ax.grid(axis="y", color=GRID, lw=1)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=2, color=BLUE, ms=7, label="held reading, ±2 standard errors"),
           plt.Line2D([], [], color=ORANGE, lw=2.5, label="candidate: three linked records"),
           plt.Line2D([], [], color=MUTED, lw=2.5, label="rival: fifth and sixth records alone")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.92), ncol=3, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.945, "PROBE-0009 · spin of each ordered route, read from three linked wall-return records", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
