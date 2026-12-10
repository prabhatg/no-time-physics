"""Agent B · PROBE-0011 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json [calibration.json]]]     (run from this directory)

(v - c)/c in units of 1e-6 for each reading, with one standard deviation (statistical and systematic in quadrature).
Blue = the six held-out readings; grey ring = the two 2011-era calibration readings (MINOS 2007 lies off the axis).
Orange band = the rival's forecast, the 2011 offset with its uncertainty; dark line = the candidate, zero.
"""
import json, math, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0011"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
cal = json.load(open(sys.argv[3] if len(sys.argv) > 3 else "inputs/calibration.json"))
NAMES = {"ICARUS-2011-short-bunch": "ICARUS, 2011 short bunches", "ICARUS-2012-bunched": "ICARUS, 2012", "Borexino-2012-bunched": "Borexino, 2012", "LVD-2012-bunched": "LVD, 2012",
         "OPERA-2012-bunched-neutrino": "OPERA, 2012", "MINOS-2015": "MINOS, 2015"}
XMAX = 34.0
o = [r for r in cal["calibration"] if r["id"] == "OPERA-2011"][0]
m = [r for r in cal["calibration"] if r["id"] == "MINOS-2007"][0]
rows = [("OPERA, November 2011", o["eps"] * 1e6, math.hypot(o["eps_stat"], (o["eps_sys_plus"] + o["eps_sys_minus"]) / 2) * 1e6, False),
        ("MINOS, 2007", m["eps"] * 1e6, m["eps_total"] * 1e6, False)]
rows += [(NAMES[h["id"]], h["eps"] * 1e6, math.hypot(h["stat"], (h["sys_plus"] + h["sys_minus"]) / 2) * 1e6, True) for h in s["held_out"]]
fig, ax = plt.subplots(figsize=(7.6, 4.5), gridspec_kw={"left": 0.27, "right": 0.97, "top": 0.78, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
R, SR = s["calibration"]["rival_eps"] * 1e6, s["calibration"]["rival_sd"] * 1e6
ax.axvspan(R - SR, R + SR, color=ORANGE, alpha=0.14, lw=0, zorder=0)
ax.axvline(R, color=ORANGE, lw=2, zorder=1)
ax.axvline(0, color=INK, lw=1.6, zorder=1)
ys = list(range(len(rows)))[::-1]
for y, (name, e, sd, held) in zip(ys, rows):
    lo, hi = e - sd, min(e + sd, XMAX)
    if e <= XMAX:
        ax.plot([lo, hi], [y, y], color=BLUE if held else MUTED, lw=3.2 if held else 2.2, solid_capstyle="round", zorder=3)
        ax.plot([e], [y], "o", ms=8, mfc=BLUE if held else "#ffffff", mec=BLUE if held else MUTED, mew=2, zorder=5)
        ax.text(e + sd + 0.8 if held else e - sd - 0.8, y, "%+.2f ± %.2f" % (e, sd) if held else "%+.1f ± %.1f" % (e, sd), va="center", ha="left" if held else "right", color=INK, fontsize=8.5)
    else:
        ax.plot([lo, XMAX], [y, y], color=MUTED, lw=2.2, solid_capstyle="butt", zorder=3)
        ax.annotate("", xy=(XMAX, y), xytext=(XMAX - 2.2, y), arrowprops={"arrowstyle": "-|>", "color": MUTED, "lw": 2.2})
        ax.text(lo - 0.8, y, "%+.0f ± %.0f, off the axis" % (e, sd), va="center", ha="right", color=INK, fontsize=8.5)
ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], color=INK)
ax.axhline(len(rows) - 2.5, color=GRID, lw=1)
ax.text(-7.6, len(rows) - 0.42, "calibration, seen", fontsize=7.5, color=INK2, va="bottom")
ax.text(-7.6, len(rows) - 2.58, "held out", fontsize=7.5, color=INK2, va="top")
ax.set_xlim(-8, XMAX)
ax.set_ylim(-0.7, len(rows) - 0.1)
ax.set_xlabel("(v − c)/c, parts in 10⁶; positive = neutrinos earlier than light", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="held-out reading, ±1 SD"),
           plt.Line2D([], [], marker="o", ls="-", lw=2.2, color=MUTED, mfc="#ffffff", ms=7, label="2011-era reading, ±1 SD"),
           plt.Line2D([], [], color=INK, lw=1.6, label="candidate: one speed"), plt.Line2D([], [], color=ORANGE, lw=2, label="rival: the 2011 offset, ±1 SD")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0011 · Neutrino time of flight over 730 km against the speed of light", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
