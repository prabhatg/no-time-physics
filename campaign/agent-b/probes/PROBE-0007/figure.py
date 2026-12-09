"""Agent B · PROBE-0007 · figure.svg from the committed score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Speed of the ranging light over the mechanical invariant speed at each site.  Blue circle = hidden
ratio (filled where light does not keep the mechanical speed, ring where it does); orange bar = fitted ratio with +/- 3
standard errors, clipped at the panel edge and drawn full height where unresolved; grey line = one speed.
"""
import json
import sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0007"})
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#8c8c8c"
BLUE, ORANGE = "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
score = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
LO, HI = 0.90, 1.10
titles = {"W": "W · strongly dispersive medium", "I": "I · weakly dispersive medium", "Z": "Z · non-dispersive medium"}
fig, axes = plt.subplots(1, 3, figsize=(10.2, 4.3), sharey=True, gridspec_kw={"wspace": 0.06, "left": 0.075, "right": 0.985, "top": 0.76, "bottom": 0.12})
fig.patch.set_facecolor("#ffffff")
for ax, fam in zip(axes, ("W", "I", "Z")):
    sites = [(k, v) for k, v in score["sites"].items() if v["family"] == fam]
    ax.axhline(1.0, color=MUTED, lw=2, zorder=1)
    for i, (name, v) in enumerate(sites):
        c, rel = v["fit_light_over_mechanical"], v["ratio_relative_se"]
        if c is None or rel is None or c <= 0 or 3 * rel > 1.0:
            lo, hi, c = LO, HI, None
        else:
            lo, hi = max(c * (1 - 3 * rel), LO), min(c * (1 + 3 * rel), HI)
        ax.plot([i, i], [lo, hi], color=ORANGE, lw=2, zorder=2, solid_capstyle="round")
        if c is not None and LO <= c <= HI:
            ax.plot([i - 0.16, i + 0.16], [c, c], color=ORANGE, lw=2, zorder=3, solid_capstyle="round")
        off = v["true_light_over_mechanical"] != 1.0
        ax.plot([i], [v["true_light_over_mechanical"]], marker="o", ms=7.5, ls="none", zorder=4, color=BLUE if off else "#ffffff", mec="#ffffff" if off else BLUE, mew=1.6 if off else 2.2)
        ax.text(i, LO + 0.006, {"slower": "called", "faster": "called", "none": "no call"}[v["light_call"]], ha="center", va="bottom", fontsize=7.5, color=INK2, zorder=6,
                bbox={"facecolor": "#ffffff", "edgecolor": "none", "pad": 1.5})
    ax.set_xticks(range(len(sites)))
    ax.set_xticklabels([k for k, _ in sites], color=INK2)
    ax.set_xlim(-0.6, len(sites) - 0.4)
    ax.set_ylim(LO, HI)
    ax.set_title(titles[fam], loc="left", fontsize=9.5, color=INK, pad=8)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(length=0, colors=INK2)
axes[0].set_ylabel("light speed over mechanical invariant speed", color=INK2)
handles = [plt.Line2D([], [], marker="o", ms=7.5, ls="none", color=BLUE, mec="#ffffff", mew=1.6, label="hidden ratio, two speeds"),
           plt.Line2D([], [], marker="o", ms=7.5, ls="none", color="#ffffff", mec=BLUE, mew=2.2, label="hidden ratio, one speed"),
           plt.Line2D([], [], color=ORANGE, lw=2, label="ranging over launches, ±3 standard errors"),
           plt.Line2D([], [], color=MUTED, lw=2, label="one speed")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.068, 0.9), ncol=4, frameon=False, fontsize=8.5, labelcolor=INK2, handletextpad=0.6, columnspacing=1.8)
fig.text(0.012, 0.955, "PROBE-0007 · is the ranging light as fast as the shuttle’s invariant speed? Site by site", fontsize=11, fontweight="bold", color=INK, va="center")
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"}) if out.endswith(".svg") else fig.savefig(out, dpi=110)
