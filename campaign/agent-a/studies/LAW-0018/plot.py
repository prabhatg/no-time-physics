"""Visualize port refocusing and shared-source Ramsey response with issued observations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import json
matplotlib.rcParams["svg.hashsalt"]="LAW-0018"
base=Path(__file__).resolve().parent
S=json.loads((base/"score.json").read_text())["observations"]
F=json.loads((base/"forecasts.json").read_text())["models"]
cases=["single_plus","refocus","asymmetric","same_sign","forced_swap"]
names=["+1","+1, −1","+1, −½","+1, +1","Swapped\n+1, −1"]
fig,axs=plt.subplots(1,3,figsize=(12,4.0))
for ax,(block,channel,title) in zip(axs,[("E0_RX","dark","Negative echo port"),("E0_RX","ramsey_plus","Ramsey +X"),("EQ_RY","dark_and_ramsey","Quadrature dark and Ramsey +Y")]):
    x=np.arange(len(cases))
    for model,marker,color,offset in [("retained_field","o","#296a77",-.13),("fresh_field","x","#a65033",.13)]:
        y=[F[model]["cases"][c]["blocks"][block]["readings"][channel] for c in cases]
        ax.plot(x+offset,y,linestyle="none",marker=marker,color=color,fillstyle="none",ms=8,label=model.replace("_"," "))
    ax.scatter(x,[S[c][block][channel] for c in cases],color="#1f2328",s=15,label="simulation")
    ax.set_xticks(x,names);ax.set_title(title,fontsize=11);ax.spines[["top","right"]].set_visible(False)
    ax.set_ylabel("Corrected probability per issued pair");ax.grid(axis="y",alpha=.2)
h,l=axs[0].get_legend_handles_labels()
fig.legend(h,l,loc="lower center",ncol=3,frameon=False)
fig.tight_layout(rect=[0,.095,1,1])
fig.savefig(base/"figure.svg",metadata={"Date":None})
