"""Agent B · PROBE-0010 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Kibble balances minus XRCD, mg at 1 kg, in each key comparison of kilogram realisations, with one standard deviation
(thick) and the 99% interval (thin).  Orange band = the 2017 gap carried from T587 with its uncertainty; grey line =
one kilogram.  Ring = the 2019 comparison, seen before the freeze and not scored; filled = held out.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0010"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
F, SF = s["forecast_gap_mg"] * 1000, s["forecast_sd_mg"] * 1000
fig, ax = plt.subplots(figsize=(7.4, 4.3), gridspec_kw={"left": 0.11, "right": 0.97, "top": 0.76, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
ax.axhspan(F - SF, F + SF, color=ORANGE, alpha=0.14, lw=0, zorder=0)
ax.axhline(F, color=ORANGE, lw=2, zorder=1)
ax.axhline(0, color=MUTED, lw=2, zorder=1)
names = list(s["comparisons"])
for i, n in enumerate(names):
    c = s["comparisons"][n]
    d, sd = c["D_mg"] * 1000, c["sd_mg"] * 1000
    ax.plot([i, i], [d - 2.576 * sd, d + 2.576 * sd], color=BLUE, lw=1.2, zorder=3)
    ax.plot([i, i], [d - sd, d + sd], color=BLUE, lw=3.2, solid_capstyle="round", zorder=4)
    ax.plot([i], [d], "o", ms=9, mfc=BLUE if c["held_out"] else "#ffffff", mec=BLUE, mew=2, zorder=5)
    ax.text(i + 0.09, d, "%+.1f" % d, va="center", ha="left", color=INK, fontsize=9)
ax.text(len(names) - 0.52, F, "2017 gap, T587", va="bottom", ha="right", color=INK2, fontsize=8)
ax.text(len(names) - 0.52, 0, "one kilogram", va="bottom", ha="right", color=INK2, fontsize=8)
ax.set_xticks(range(len(names)))
ax.set_xticklabels([n.replace("CCM.M-K8.", "") + ("\nseen, not scored" if not s["comparisons"][n]["held_out"] else "\nheld out") for n in names], color=INK)
ax.set_xlim(-0.5, len(names) - 0.5)
ax.set_ylabel("Kibble balances minus XRCD, µg at 1 kg", color=INK2)
ax.grid(axis="y", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="weighted difference, ±1 SD (thick) and 99% (thin)"),
           plt.Line2D([], [], color=ORANGE, lw=2, label="candidate: the 2017 gap persists"), plt.Line2D([], [], color=MUTED, lw=2, label="rival: one kilogram")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.915), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.945, "PROBE-0010 · Kibble balances against silicon spheres after the redefinition", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
