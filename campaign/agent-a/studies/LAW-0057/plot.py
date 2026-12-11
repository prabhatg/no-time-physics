"""Plot the registered primary phase pairs, using the replay output only."""
import json
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams["svg.hashsalt"] = "LAW-0057"
data = json.loads(Path(sys.argv[1]).read_text())
colors = ("#176f81", "#8c4e81")
fig, (ax, contrast_ax) = plt.subplots(
    2, 1, figsize=(8.4, 6), sharex=True, layout="constrained",
    gridspec_kw={"height_ratios": [2, 1]},
)
for n, pair in enumerate(data["pairs"]):
    for c, color in enumerate(colors):
        lo, hi = (row["phase"][c] for row in data["cases"][2*n:2*n+2][::-1])
        dx = (-0.10, 0.10)[c]
        ax.plot([n+dx, n+dx], [lo, hi], color=color, alpha=0.55)
        ax.scatter(n+dx, hi, marker="^", color=color, label=f"{'AB'[c]} forward" if n == 0 else None)
        ax.scatter(n+dx, lo, marker="v", facecolors="white", edgecolors=color,
                   label=f"{'AB'[c]} reverse" if n == 0 else None)
        contrast_ax.scatter(n+dx, pair["odd_phase_rad"][c], color=color, marker=("o","s")[c])
for panel in (ax, contrast_ax):
    panel.axhline(0, color="#9297a3", linewidth=0.6, zorder=0)
    panel.grid(axis="y", alpha=0.25)
    panel.spines[["top", "right"]].set_visible(False)
ax.set(title="Clock A changes under reversal at fixed per-channel occupations", ylabel="Local phase (rad)")
ax.legend(loc="upper left", ncols=2, frameon=False, fontsize=9)
contrast_ax.set(ylabel="Half difference (rad)", xlabel="Allocation (A, B, spectator) in sixteenths")
contrast_ax.set_xticks(range(len(data["pairs"])), ["/".join(map(str, p["allocation"])) for p in data["pairs"]])
fig.savefig(sys.argv[2], metadata={"Date": None})
