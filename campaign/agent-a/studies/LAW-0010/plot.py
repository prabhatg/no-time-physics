"""Report held object mean residuals and paired held prediction losses."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import csv

BASE=Path(__file__).resolve().parent
matplotlib.rcParams["svg.hashsalt"]="LAW-0010"
data=json.loads((BASE/"scores.json").read_text())
with (BASE/"held_covariates.csv").open() as f:
    cov=list(csv.DictReader(f))
z=np.array([float(r["redshift"]) for r in cov]).reshape(-1,3)[:,0]
groups=data["object_predictions_residuals"]
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.4,4.0),gridspec_kw={"width_ratios":[1.6,1]})
for label,name,color,marker in [("DES_transfer","DES transfer","#116d70","o"),("static","Static","#af5e37","x")]:
    residual=np.array([r["residual_dex"][label] for r in groups]).reshape(-1,3).mean(axis=1)
    ax.scatter(z,residual,s=14,color=color,marker=marker,alpha=.62,label=name)
ax.axhline(0,color="#646464",lw=.8)
ax.set(xlabel="Quasar redshift",ylabel="Mean observed − forecast across three bands (dex)")
ax.legend(frameon=False)
for i,(model,name) in enumerate([("static","Static"),("mild","Mild stretch"),("FLRW","FLRW")]):
    entry=data["models"][model]
    lo,hi=entry["paired_99pct_bootstrap_interval"]
    center=entry["mse_minus_DES_dex2"]
    bx.hlines(i,lo,hi,color="#116d70",lw=2)
    bx.scatter(center,i,color="#151515",s=23,zorder=3)
bx.axvline(0,color="#646464",ls="--",lw=1)
bx.set_yticks([0,1,2],["Static","Mild stretch","FLRW"])
bx.set(xlabel="Paired mean-square loss minus DES (dex²)")
bx.invert_yaxis()
for a in [ax,bx]: a.spines[["top","right"]].set_visible(False)
fig.tight_layout()
fig.savefig(BASE/"figure.svg",metadata={"Date":None})
