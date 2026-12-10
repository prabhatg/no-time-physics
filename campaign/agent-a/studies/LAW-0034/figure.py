from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "law34-phase"
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
data=json.loads((root/"result.json").read_text())
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.6),layout="constrained")
labels=["Bare energies","Internal hopping","One reaction","Both reactions"]
values=[data["counts_total_then_a1"][k][1] for k in ("bare","hop","first","both")]
bars=ax.barh(labels,values,color=["#9ab4c6","#6d98b6","#406f9b","#008073"])
ax.set_xscale("log")
ax.set_xlim(.65,30000)
ax.set_xlabel("Allowed responses after fixing A (log scale)")
ax.set_title("What energy preservation selects",loc="left")
ax.invert_yaxis()
ax.bar_label(bars,padding=4,fmt="%d")
for y,(label,values) in enumerate([("Matched inputs",data["paths"]["matched"]["residues"]),
                                  ("Changed C input",data["paths"]["changed"]["residues"]),
                                  ("Nonlinear rival",data["nonlinear"]["held"])]):
    for i,(value,color) in enumerate(zip(values,["#a54d13","#175d88","#008073"])):
        bx.scatter(value,y,s=95,c=color,label="ABC"[i] if y==0 else None)
        bx.annotate(str(value),(value,y),xytext=(0,10),textcoords="offset points",ha="center")
bx.set(yticks=range(3),yticklabels=["Matched inputs","Changed C input","Nonlinear rival"],
       xticks=[0,4,8,12,16],xlim=(-.4,17),ylim=(2.7,-.6),xlabel="Phase residue (1/17 turn)")
bx.set_title("What the three clocks read",loc="left")
bx.legend(loc="lower left",ncol=3,frameon=False,fontsize=8)
for panel in (ax,bx):
    panel.spines[["top","right"]].set_visible(False)
    panel.grid(axis="x",alpha=.15)
fig.savefig(root/"phase.svg",metadata={"Date":None})
