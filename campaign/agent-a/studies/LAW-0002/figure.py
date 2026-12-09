"""Compare the two same-marginal launch programs in their natural units."""
import csv
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

HERE = Path(__file__).parent
with (HERE / "scores.csv").open() as inp:
    data = list(csv.DictReader(inp))
fig, axes = plt.subplots(1, 3, figsize=(9.5, 3.6))
for ax, channel, title in zip(axes, ["ramsey_bright","survival","long_excursion"],
                             ["Ramsey bright","Decay survivor","Turning mark above 1.1"]):
    rows = {r["program"]:r for r in data if r["channel"] == channel}
    x = [0, 1]
    for key,style,color,label in [("retained_pair","o","#246599","Retained pair"),
                                  ("marginals_only","x","#a54528","Marginals only")]:
        ax.plot(x, [float(rows[k][key]) for k in ("intact","shuffled")], marker=style,
                color=color, linewidth=1.25, label=label, alpha=.9)
    ax.scatter(x, [float(rows[k]["measured"]) for k in ("intact","shuffled")], marker="s",
               edgecolors="#111111", facecolors="none", s=65, linewidth=1, label="Issued simulation",zorder=5)
    ax.set_title(title, fontsize=11, loc="left")
    ax.set_ylabel("Probability per issued launch")
    ax.set_xticks(x,["Intact","Permuted"])
    ax.set_xlim(-.15,1.15)
    ax.yaxis.set_major_locator(MaxNLocator(5))
    ax.ticklabel_format(axis="y", style="plain", useOffset=False)
    ax.spines[["right","top"]].set_visible(False)
    ax.grid(axis="y",alpha=.15)
handles,labels=axes[0].get_legend_handles_labels()
fig.legend(handles,labels,loc="lower center",ncol=3,frameon=False,fontsize=9)
fig.tight_layout(rect=(0,.09,1,1))
fig.savefig(HERE/"figure.png",dpi=145,metadata={"Software":"Matplotlib"})
