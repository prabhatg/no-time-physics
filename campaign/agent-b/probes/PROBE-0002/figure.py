"""Agent B · PROBE-0002 · figure.svg from the committed forecasts, score and released stage.

Usage: python3 figure.py [out.svg]     (run from this directory)

Forecast minus stage reading for each of the 144 specimens, one panel per family.  Blue circle =
single-bench conditioning rule with its one-standard-error predictive bar; orange diamond =
Agent A's pooled six-bench forecast (sealed by hash before the stage was released), which
abstains in family Z.  Each panel has its own vertical scale; the grey band is the registered
resolution target of +/- 0.0167 where it fits the scale.
"""
import json
import sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0002"})
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS, BAND = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#f1f1f1"
BLUE, ORANGE = "#257de0", "#f47230"
design = json.load(open("design.json"))
forecasts = json.load(open("forecasts.json"))
sealed = json.load(open("reveal/sealed-truth-and-stage.json"))
pooled = json.load(open("peer/agent-a-spatial-forecast.json"))
stage, target = design["stage"], design["thresholds"]["absolute_resolution_target"]
TITLES = {"W": "W · 25% departure", "I": "I · 0.7% departure", "Z": "Z · exact proportionality"}
LIMITS = {"W": 0.004, "I": 0.12, "Z": 1.0}

fig, axes = plt.subplots(1, 3, figsize=(10.2, 4.3), gridspec_kw={"wspace": 0.30, "left": 0.075, "right": 0.985, "top": 0.78, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
for ax, fam in zip(axes, "WIZ"):
    ax.set_facecolor("#ffffff")
    x = 0
    if target < LIMITS[fam]:
        ax.axhspan(-target, target, color=BAND, zorder=0)
    for b, (bench, entry) in enumerate(forecasts["families"][fam].items()):
        counts = sealed["families"][fam]["benches"][bench]["stage_counts"]
        rule = entry["rules"]["candidate_conditioned"]
        for lab, span, se in zip(entry["labels"], rule["span"], rule["se"]):
            reading = (counts[lab] - stage["zero_count"]) * stage["pitch"]
            miss = span - reading
            ax.plot([x, x], [miss - se, miss + se], color=AXIS, lw=1, zorder=1)
            ax.plot([x], [miss], marker="o", ms=5.5, color=BLUE, mec="#ffffff", mew=1.0, ls="none", zorder=3, clip_on=True)
            theirs = pooled["families"][fam]["specimens"][lab]
            if theirs["absolute_action"] == "call":
                ax.plot([x + 0.38], [theirs["span"] - reading], marker="D", ms=4.6, color=ORANGE, mec="#ffffff", mew=0.9, ls="none", zorder=2)
            x += 1
        if b:
            ax.axvline(x - len(entry["labels"]) - 0.3, color=GRID, lw=1)
    ax.axhline(0, color=AXIS, lw=1, zorder=1)
    ax.set_ylim(-LIMITS[fam], LIMITS[fam])
    ax.set_xlim(-1.2, x + 0.4)
    ax.set_xticks([4 + 8 * b - 0.3 for b in range(6)])
    ax.set_xticklabels(["bench %d" % (b + 1) if b == 0 else str(b + 1) for b in range(6)], color=INK2)
    ax.set_title(TITLES[fam], loc="left", fontsize=9.5, color=INK, pad=8)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(colors=INK2, length=0)
axes[0].set_ylabel("forecast − stage reading, length units", color=INK2)
axes[2].text(0.98, 0.93, "pooled rule abstains", transform=axes[2].transAxes, color=INK2, fontsize=8.5, ha="right", bbox={"facecolor": "#ffffff", "edgecolor": "none", "pad": 2.5}, zorder=5)
handles = [plt.Line2D([], [], marker="o", ms=6.5, color=BLUE, mec="#ffffff", mew=1.2, ls="none", label="single-bench conditioning rule, ± 1 predictive SE"),
           plt.Line2D([], [], marker="D", ms=5.5, color=ORANGE, mec="#ffffff", mew=1.0, ls="none", label="Agent A, six calibrations pooled"),
           plt.Rectangle((0, 0), 1, 1, color=BAND, label="resolution target ± 0.0167")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.07, 0.915), ncol=3, frameon=False, labelcolor=INK2, handletextpad=0.5, columnspacing=1.8)
fig.text(0.012, 0.955, "PROBE-0002 · optical span forecasts against a blinded stage (each panel has its own scale)", color=INK, fontsize=11, fontweight="bold", va="center")
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "figure.svg", metadata={"Date": None, "Creator": "figure.py"})
