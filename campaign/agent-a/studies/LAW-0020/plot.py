"""Generate the LAW-0020 joint phase-analyzer comparison from issued counts."""
import json
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

mpl.rcParams.update({"svg.hashsalt": "law-0020", "font.family": "DejaVu Sans", "font.size": 10})
f = json.loads(Path("forecasts.json").read_text())
s = json.loads(Path("score.json").read_text())
routes = f["routes_in_order"]
labels = ["Interleaved", "Grouped", "Commuting", "Bus contact bypassed", "Mid-loop bus record"]
fig, ax = plt.subplots(figsize=(8.2, 3.8), layout="constrained")
for y, route in enumerate(routes):
    lo, hi = f["CHSH"][route]["joint_99pct_limits"]
    ax.hlines(y, lo, hi, lw=5, color="#6698c2", zorder=1)
    ax.vlines([lo, hi], y-.09, y+.09, color="#406e96", lw=1.2, zorder=1)
    observed = s["primary"][route]["issued_S"]
    ax.plot(observed, y, "o", ms=5, color="#1a222c", zorder=3)
    ax.text(hi+.055, y, f"{observed:.4f}", va="center", color="#293a4a", fontsize=9)
ax.axvline(2, color="#a84b31", lw=1.25, ls="--")
ax.set_yticks(range(5), labels)
ax.set_ylim(4.5, -.5)
ax.set_xlim(-.12, 3.19)
ax.set_xlabel("CHSH statistic S across all issued clock pairs")
ax.set_title("Changing contact order changes the joint clock correlation", loc="left")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", alpha=.15)
ax.legend(handles=[Line2D([],[],color="#6698c2",lw=4,label="Joint 99% forecast band"),
                   Line2D([],[],color="#1a222c",marker="o",linestyle="",label="Simulation"),
                   Line2D([],[],color="#a84b31",ls="--",label="Local-record upper bound")],
          loc="lower right", frameon=False, fontsize=8)
fig.savefig("figure.svg", metadata={"Date":None})
