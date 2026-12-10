"""Agent B · PROBE-0012 · figure.svg from a score file.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Mean spin of the particles in each of the eight two-record cells.  Blue dot = held reading with +/- 2 standard errors;
orange tick = candidate forecast (both pair tables jointly); grey tick = the rival that forecasts each cohort from its
own pair table.  Left group: the (second, fifth) cohort; right group: the (second, sixth) cohort.
"""
import json, math, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0012"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
score = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
cs = score["conditional_spin"]
ORDER = ["25_late_late", "25_early_late", "25_late_early", "25_early_early", "26_late_late", "26_early_late", "26_late_early", "26_early_early"]
NAMES = ["A", "A\nexchanged", "B or C", "B or C\nexchanged", "A or B", "A or B\nexchanged", "C", "C\nexchanged"]
xs = [0, 1, 2, 3, 4.7, 5.7, 6.7, 7.7]
fig, ax = plt.subplots(figsize=(8.8, 4.6), gridspec_kw={"left": 0.085, "right": 0.985, "top": 0.76, "bottom": 0.2})
fig.patch.set_facecolor("#ffffff")
for x, c in zip(xs, ORDER):
    v = cs[c]
    se = math.sqrt(max(1e-12, 0.98 - v["observed"] ** 2) / max(1, v["particles"] * 0.98))
    ax.plot([x - 0.32, x + 0.32], [v["own_pair"]] * 2, color=MUTED, lw=2.5, solid_capstyle="round", zorder=2)
    ax.plot([x - 0.32, x + 0.32], [v["candidate"]] * 2, color=ORANGE, lw=2.5, solid_capstyle="round", zorder=3)
    ax.plot([x, x], [v["observed"] - 2 * se, v["observed"] + 2 * se], color=BLUE, lw=2, zorder=4)
    ax.plot([x], [v["observed"]], "o", ms=7.5, mfc=BLUE, mec="#ffffff", mew=1.5, zorder=5)
    ax.text(x, -0.2, "n = %s" % format(v["particles"], ","), transform=ax.get_xaxis_transform(), ha="center", va="top", color=INK2, fontsize=7.5)
ax.axvline(3.85, color=GRID, lw=1)
ax.text(1.5, 1.02, "(second, fifth) cohort", transform=ax.get_xaxis_transform(), ha="center", va="bottom", color=INK2, fontsize=8.5)
ax.text(6.2, 1.02, "(second, sixth) cohort", transform=ax.get_xaxis_transform(), ha="center", va="bottom", color=INK2, fontsize=8.5)
ax.set_xticks(xs)
ax.set_xticklabels(NAMES, color=INK)
ax.set_xlim(-0.6, 8.3)
ax.set_ylabel("mean spin along +X in the cell", color=INK2)
ax.grid(axis="y", color=GRID, lw=1)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=2, color=BLUE, ms=7, label="held reading, ±2 standard errors"),
           plt.Line2D([], [], color=ORANGE, lw=2.5, label="candidate: both pair tables jointly"),
           plt.Line2D([], [], color=MUTED, lw=2.5, label="rival: each cohort from its own table")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=3, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0012 · spin in each two-record cell when no particle carries all three records", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
