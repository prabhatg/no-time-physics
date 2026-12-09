"""Compare same monitor settings on resonance and off resonance with separately read clock B."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
matplotlib.rcParams["svg.hashsalt"]="LAW-0016"
base=Path(__file__).resolve().parent
fo=json.loads((base/"forecasts.json").read_text())["cases"]
z=json.loads((base/"scores.json").read_text())["cases"]
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.5,4.3))
for prefix,label,color in [("detuned","Detuned","#326486"),("resonant","On resonance","#ab5433")]:
    keys=[prefix+"_"+k for k in ("off","mid","strong")]
    ax.plot([0,1,2],[fo[k]["candidate"]["fate_A_B_escapeA_escapeB"][1] for k in keys],color=color,label=label)
    ax.scatter([0,1,2],[z[k]["terminal_per_issue"][1] for k in keys],color=color,s=23)
ax.set(xlabel="Marking strength γ/g",ylabel="B occupancy per issued pair")
ax.set_xticks([0,1,2],["0","3.1","40"])
ax.legend(frameon=False)
for x,k in enumerate(["detuned_mid","resonant_mid","reverse_detuning"]):
    bx.plot(x,fo[k]["candidate"]["measurement_work_in"],"o",ms=10,fillstyle="none",color="#326486")
    bx.plot(x,z[k]["work_inferred"],".",ms=7,color="#202020")
bx.axhline(0,color="grey",lw=.6)
bx.set(xlabel="Detuning Δ/g at medium monitoring",ylabel="Signed monitor work into clocks (energy units)")
bx.set_xticks([0,1,2],["+4","0","−4"])
fig.text(.5,.01,"Lines and open circles: predictions. Points: B occupancy and work inferred from an independent coherence cohort.",ha="center",fontsize=9)
for a in [ax,bx]: a.spines[["top","right"]].set_visible(False)
fig.tight_layout(rect=[0,.065,1,1])
fig.savefig(base/"figure.svg",metadata={"Date":None})
