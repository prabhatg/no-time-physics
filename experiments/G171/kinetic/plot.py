import csv
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
modes=list(csv.DictReader((root/"modes.csv").open()))
sensors=list(csv.DictReader((root/"sensor.csv").open()))
matplotlib.rcParams.update({"svg.hashsalt":"G171-kinetic","font.size":10})
fig,(left,right)=plt.subplots(1,2,figsize=(8.5,3.7),layout="constrained")
colors=["#325c88","#ba542b"]
for h,color,name in (("1",colors[0],"Momentum"),("2",colors[1],"Kinetic energy")):
    group=[r for r in modes if r["harmonic"]==h]
    x=[int(r["sites"]) for r in group]
    y=[float(r["ratio"]) for r in group]
    se=[float(r["mc_se"]) for r in group]
    left.plot(x,[float(r["exact"]) for r in group],color=color)
    left.errorbar(x,y,yerr=se,color=color,label=name,fmt="o")
left.set(xlabel="Ring sites",ylabel="Fraction of initial Fourier mode",title="Bulk transport")
left.set_xticks([16,32,64])
left.legend(frameon=False)
cases=["positive_active","negative_active","mixture_active"]
for j,(obs,color,label) in enumerate(zip(("pd","ed"),colors,("Momentum / |launch impulse|","Energy / launch energy"))):
    records=[next(r for r in sensors if r["case"]==case and r["attempts"]=="256" and r["observable"]==obs) for case in cases]
    right.bar(np.arange(3)+.34*(j-.5),[float(r["mean"])/2 for r in records],width=.32,color=color,label=label,
              yerr=[float(r["mc_se"])/2 for r in records],capsize=2)
right.axhline(0,color="#606060",linewidth=.8)
right.set_xticks(range(3),["Positive","Negative","Mixture"])
right.set(title="Finite detector after 256 proposals",ylabel="Normalized detector record")
right.legend(frameon=False,fontsize=8)
for axis in (left,right):
    axis.spines[["top","right"]].set_visible(False)
fig.savefig(root/"figure.svg",metadata={"Date":None})
