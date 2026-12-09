"""Portable comparison figure from registered numbers and actual observations."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

matplotlib.rcParams["svg.hashsalt"]="LAW-0004"
base=Path(__file__).resolve().parent
with (base/"forecasts.json").open() as f: preds=json.load(f)
with (base/"scores.json").open() as f: scores=json.load(f)
keys=["retained","reversed","recorded","phase_scrambled_reference","unmarked_echo","idle_load"]
names=["Retain","Reverse","Read source z","Scramble load","Unmarked","Idle"]
channels=["signed_work_into_battery","ramsey_bright","survival"]
labels=["Work into load (gap units)","Ramsey bright per issue","Survival per issue"]
fig,axs=plt.subplots(1,3,figsize=(12,4.6),sharey=True)
for j,(ax,channel,label) in enumerate(zip(axs,channels,labels)):
    y=np.arange(len(keys))
    candidate=[preds[k]["retained"][channel] for k in keys]
    dephasing=[preds[k]["terminal_dephasing"][channel] for k in keys]
    observed=[scores[k]["observed_per_issue"][channel] for k in keys]
    se=[np.sqrt(preds[k]["retained"]["sampling_covariance_per_estimated_mean"][j][j]) for k in keys]
    ax.plot(candidate,y-.14,"o",color="#15735e",ms=7,fillstyle="none",mew=1.6)
    ax.plot(dephasing,y+.12,"x",color="#a8482b",ms=7,mew=1.5)
    if j>0:
        mean="mean_only_ramsey" if j==1 else "mean_only_survival"
        ax.plot([preds[k]["retained"][mean] for k in keys],y+.12,"|",color="#997119",ms=11,mew=2)
    ax.errorbar(observed,y,xerr=se,fmt=".",color="#1c1d26",ms=6,lw=2)
    ax.set_xlabel(label)
    ax.grid(axis="x",alpha=.25)
    ax.spines[["right","top"]].set_visible(False)
axs[0].set_yticks(np.arange(len(keys)),names)
axs[0].invert_yaxis()
fig.suptitle("Equal axial records leave distinct work and clock readings",fontsize=15)
legend=[Line2D([],[],marker=m,color=c,linestyle="none",label=l,fillstyle="none" if m=="o" else "full")
        for m,c,l in [("o","#15735e","Retained source"),("x","#a8482b","Dephased source"),
                      ("|","#997119","Mean gate"),(".","#1c1d26","Simulation ±1 SE")]]
fig.legend(handles=legend,loc="lower center",ncol=4,frameon=False)
fig.tight_layout(rect=[0,.09,1,.93])
fig.savefig(base/"figure.svg",metadata={"Date":None})
