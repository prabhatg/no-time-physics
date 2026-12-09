"""Agent B · PROBE-0006 · figure.svg from the committed score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Three published routes to h/m_u, as parts per billion from their weighted mean.  Blue circle with a thick bar =
value with its standard uncertainty; thin bar = the same uncertainty times the CODATA 2022 expansion factor.
"""
import json
import sys
from decimal import Decimal as D
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0006"})
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#8c8c8c"
BLUE = "#257de0"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
mean = D(s["joint"]["weighted_mean"])
factor = float(D(s["joint"]["expansion_factor"]))
rows = [("Cs133", "Caesium recoil, 2018"), ("Rb87", "Rubidium recoil, 2020"), ("electron", "Electron moment and QED, 2023")]
fig, ax = plt.subplots(figsize=(8.4, 3.3), gridspec_kw={"left": 0.30, "right": 0.97, "top": 0.70, "bottom": 0.20})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=MUTED, lw=2, zorder=1)
for i, (key, label) in enumerate(rows):
    e = s["h_over_m_u"][key]
    x = float((D(e["value"]) / mean - 1) * D("1e9"))
    se = float(D(e["relative_standard_uncertainty"]) * D("1e9"))
    y = len(rows) - 1 - i
    ax.plot([x - factor * se, x + factor * se], [y, y], color=BLUE, lw=1, alpha=0.55, zorder=2, solid_capstyle="round")
    ax.plot([x - se, x + se], [y, y], color=BLUE, lw=2.5, zorder=3, solid_capstyle="round")
    ax.plot([x], [y], marker="o", ms=8, color=BLUE, mec="#ffffff", mew=1.6, ls="none", zorder=4)
    ax.text(x, y + 0.24, "%+.2f ± %.2f" % (x, se), ha="center", va="bottom", fontsize=8.5, color=INK2)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([label for _, label in rows][::-1], color=INK)
ax.set_ylim(-0.6, len(rows) - 0.3)
ax.set_xlabel("h/m_u, parts per billion from the weighted mean of the three", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color(AXIS)
ax.tick_params(length=0, colors=INK2)
handles = [plt.Line2D([], [], marker="o", ms=8, color=BLUE, mec="#ffffff", mew=1.6, lw=2.5, label="published value ± standard uncertainty"),
           plt.Line2D([], [], color=BLUE, lw=1, alpha=0.55, label="± 2.5 × uncertainty (CODATA 2022 expansion)"),
           plt.Line2D([], [], color=MUTED, lw=2, label="weighted mean")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.86), ncol=3, frameon=False, fontsize=8.5, labelcolor=INK2, handletextpad=0.6, columnspacing=1.6)
fig.text(0.02, 0.94, "PROBE-0006 · one action quantum per atomic mass unit, by three published routes", fontsize=11, fontweight="bold", color=INK, va="center")
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"}) if out.endswith(".svg") else fig.savefig(out, dpi=120)
