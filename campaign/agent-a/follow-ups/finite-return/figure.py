import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "finite-return-101"
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
primary = json.loads((root / "summary.json").read_text())
cal = json.loads((root / "injection.json").read_text())
fig, axes = plt.subplots(1, 2, figsize=(9, 3.7), layout="constrained")
for ax, s, name in zip(axes, primary, ("Weaker binding", "Stronger binding")):
    before = [r["hits"] for r in s["tests"] if r["budget"] == 8388608]
    after = [cal[str(s["u"])+"-"+key]["hits"] for key in ["contact","equal","reader"]]
    for x, data, color, label in [(-.18,before,"#364879","Original test"),(.18,after,"#007b64","With calibration")]:
        bars = ax.bar([i+x for i in range(3)], data, width=.34, color=color, label=label)
        ax.bar_label(bars, padding=2, fontsize=9)
    ax.set(xticks=range(3),xticklabels=["Clock shift","Equal phases","Reader bias"],
           ylim=(0,330),yticks=[0,64,128,192,256],title=name)
    ax.spines[["top","right"]].set_visible(False)
    ax.legend(loc="upper center", ncol=2, frameon=False, fontsize=8)
axes[0].set_ylabel("Detections out of 256 trials")
fig.savefig(root / "detections.svg", metadata={"Date":None})
