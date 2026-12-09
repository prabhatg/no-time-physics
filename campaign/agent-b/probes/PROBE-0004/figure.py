"""Agent B · PROBE-0004 · figure.svg from the committed score and forecasts.

Usage: python3 figure.py [out.svg [score.json forecasts.json]]     (run from this directory)

Double-pulse turning displacement of each bench.  Blue circle = mean stage length of its three double-pulse
launches (filled where the drive compressed, ring where it added); orange bar = the optical candidate's
estimate with +/- 3 standard errors, clipped at the panel edge; grey line = records-only additive forecast.
"""
import json
import sys
import numpy as np
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0004"})
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#8c8c8c"
BLUE, ORANGE = "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
paths = sys.argv[2:4] if len(sys.argv) > 3 else ["score.json", "forecasts.json"]
score, fc = (json.load(open(p)) for p in paths)
ADD = float(np.sqrt(1 + 2.45 ** 2) - 1)
LO, HI = 1.38, 1.80
titles = {"W": "W · well conditioned", "I": "I · 0.7% departure", "Z": "Z · proportional"}
fig, axes = plt.subplots(1, 3, figsize=(10.2, 4.3), sharey=True, gridspec_kw={"wspace": 0.06, "left": 0.075, "right": 0.985, "top": 0.76, "bottom": 0.12})
fig.patch.set_facecolor("#ffffff")
for ax, fam in zip(axes, ("W", "I", "Z")):
    calls = [c for c in score["additivity_calls"] if c["family"] == fam]
    ax.axhline(ADD, color=MUTED, lw=2, zorder=1)
    for i, c in enumerate(calls):
        est = ADD + c["shift"]
        lo, hi = max(est - 3 * c["se"], LO), min(est + 3 * c["se"], HI)
        ax.plot([i, i], [lo, hi], color=ORANGE, lw=2, zorder=2, solid_capstyle="round")
        if LO <= est <= HI:
            ax.plot([i - 0.16, i + 0.16], [est, est], color=ORANGE, lw=2, zorder=3, solid_capstyle="round")
        stage = score["families"][fam]["benches"][c["bench"]]["double_pulse_stage_mean"]
        compressed = c["gain"] < 1
        ax.plot([i + 0.0], [stage], marker="o", ms=7.5, ls="none", zorder=4, color=BLUE if compressed else "#ffffff", mec="#ffffff" if compressed else BLUE, mew=1.6 if compressed else 2.2)
        ax.text(i, LO + 0.012, {"shorter": "called", "none": "no call", "longer": "longer"}[c["call"]], ha="center", va="bottom", fontsize=7.5, color=INK2, zorder=6, bbox={"facecolor": "#ffffff", "edgecolor": "none", "pad": 1.5})
    ax.set_xticks(range(len(calls)))
    ax.set_xticklabels([c["bench"] for c in calls], color=INK2)
    ax.set_xlim(-0.6, len(calls) - 0.4)
    ax.set_ylim(LO, HI)
    ax.set_title(titles[fam], loc="left", fontsize=9.5, color=INK, pad=8)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(length=0, colors=INK2)
axes[0].set_ylabel("double-pulse turning displacement, T571 length units", color=INK2)
handles = [plt.Line2D([], [], marker="o", ms=7.5, ls="none", color=BLUE, mec="#ffffff", mew=1.6, label="stage, drive compressed"),
           plt.Line2D([], [], marker="o", ms=7.5, ls="none", color="#ffffff", mec=BLUE, mew=2.2, label="stage, drive additive"),
           plt.Line2D([], [], color=ORANGE, lw=2, label="three-colour ranging, ±3 standard errors"),
           plt.Line2D([], [], color=MUTED, lw=2, label="records-only additive forecast")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.068, 0.9), ncol=4, frameon=False, fontsize=8.5, labelcolor=INK2, handletextpad=0.6, columnspacing=1.8)
fig.text(0.012, 0.955, "PROBE-0004 · which benches compress the double pulse, as seen by a stage and by three-colour ranging", fontsize=11, fontweight="bold", color=INK, va="center")
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"}) if out.endswith(".svg") else fig.savefig(out, dpi=110)
