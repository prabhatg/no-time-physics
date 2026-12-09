"""Registered two-instrument readouts. Generated from issue ledgers and predictions."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE=Path(__file__).resolve().parent
matplotlib.rcParams["svg.hashsalt"]="LAW-0012"
raw=json.loads((BASE/"scores.json").read_text())
fo=json.loads((BASE/"forecasts.json").read_text())["cases"]
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4.0))
for i,(case,color) in enumerate([("mixture_A","#246180"),("mixture_B","#b05a37")]):
    x=np.arange(4)+(i-.5)*.18
    ax.plot(x,fo[case]["ordered_races"]["phase_probs"],"o",fillstyle="none",color=color,ms=9)
    ax.scatter(x,raw[case]["rotor"],color=color,s=13,label=case.replace("mixture_","Route "))
    val=fo[case]["ordered_races"]["survival"]
    bx.plot(i,val,"o",ms=10,fillstyle="none",color=color)
    bx.scatter(i,raw[case]["live"],s=20,color=color)
    bx.plot(i,fo[case]["single_rotor_equivalence"]["survival"],marker="x",ms=8,color="#444444")
ax.set_xticks(range(4))
ax.set_ylim(.235,.262)
ax.set(xlabel="Terminal rotor register",ylabel="Probability per issued clock pair")
ax.legend(frameon=False)
ax.set_title("First instrument: matched phase populations")
bx.set_xticks([0,1],["Route A","Route B"])
bx.set_xlim(-.45,1.45)
bx.set(ylabel="Fraction surviving to reunion",ylim=(.17,.37))
bx.set_title("Second instrument: distinct survival")
fig.text(.5,.01,"Circles: local-race forecast; points: simulation; crosses: common-rotor survival rule.",ha="center",fontsize=9)
for a in (ax,bx): a.spines[["top","right"]].set_visible(False)
fig.tight_layout(rect=[0,.055,1,1])
fig.savefig(BASE/"figure.svg",metadata={"Date":None})
