import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "law-35"
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
report=json.loads((root/"result.json").read_text())
fig,ax=plt.subplots(figsize=(7.2,3.8),layout="constrained")
for key, label, shape, colour in [("adjacent","Two totals (15 and 16)","o","#22538a"),
                                  ("vacuum","One empty mode at every total","s","#bd561a")]:
    distances=report[key]["precision"]["distances"]
    ax.plot(range(1,17),distances,marker=shape,color=colour,lw=1.7,label=label)
ax.set(xticks=range(1,17),yticks=range(0,16,2),xlabel="Unit increment in packet content",
       ylabel="Worst-case error (multiples of ε)",
       title="How far each phase increment is from the calibrated first one")
ax.legend(frameon=False,loc="upper left",fontsize=8)
ax.spines[["top","right"]].set_visible(False)
ax.grid(axis="y",alpha=.18)
fig.savefig(root/"error.svg",metadata={"Date":None})
