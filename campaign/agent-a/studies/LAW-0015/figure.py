from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
here=Path(__file__).parent
f=json.loads((here/"forecasts.json").read_text())["nominal"]
s=json.loads((here/"scores.json").read_text())
labels=["one","early_split","late_split"];x=np.arange(3)
fig,axes=plt.subplots(1,2,figsize=(9.2,3.8))
for ax,quantity,rival,actual,title,ylabel in [(axes[0],"issued_survival","all_lab_energy_as_heat_survival","issued_survival_reading","Decay clock","Survival per issued copy"),
 (axes[1],"issued_position","terminal_equal_spacing_position","issued_position_reading","Surveyed shuttle position","Length units per issued copy")]:
    ax.plot(x,[f[k][quantity] for k in labels],"-o",label="Inventory and capture records",color="#235f7e")
    ax.plot(x,[f[k][rival] for k in labels],"--x",label="Lab energy as heat" if ax==axes[0] else "Equal spacing from endpoint",color="#ac552a")
    ax.scatter(x,[s[k][actual] for k in labels],marker="s",facecolors="none",edgecolors="#111",s=65,label="Independent readout",zorder=5)
    ax.set_xticks(x,["One packet","Early split","Late split"]);ax.set_title(title,loc="left");ax.set_ylabel(ylabel);ax.set_xlim(-.15,2.15)
    ax.spines[["right","top"]].set_visible(False);ax.grid(axis="y",alpha=.17)
    ax.legend(loc="best",fontsize=7,frameon=False)
fig.tight_layout();fig.savefig(here/"figure.png",dpi=145,metadata={"Software":"Matplotlib"})
