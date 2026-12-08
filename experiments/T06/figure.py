from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
with (root / "readings.csv").open() as source:
    data = list(csv.DictReader(source))[2:]
with (root / "windows.csv").open() as source:
    windows = list(csv.DictReader(source))
fig, axes = plt.subplots(1, 2, figsize=(9.3, 3.5), layout="constrained")
for name, shift, color in [("A", -.17, "#225183"), ("B", .17, "#a04524")]:
    axes[0].bar(np.arange(4)+shift, [float(r["Q_"+name]) for r in data],
                width=.32, color=color, label="Probe "+name)
    axes[1].plot(range(4), [float(r["Q_"+name]) for r in windows],
                 marker="o", color=color, label="Probe "+name)
axes[0].set_xticks(range(4), ["Reference", "Longer arm", "Swapped", "Repeated A"], rotation=15)
axes[0].set_title("Readings after complete collection", loc="left")
axes[1].set_xticks(range(4), ["7.4%", "43.6%", "84.3%", "100%"])
axes[1].set_xlabel("Fraction of launches collected")
axes[1].set_title("Longer arm, widening collection window", loc="left")
for ax in axes:
    ax.set_ylabel("Signed phase reading")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, .70)
    ax.legend(frameon=False)
fig.savefig(root/"T06_reunion.png", dpi=155)
