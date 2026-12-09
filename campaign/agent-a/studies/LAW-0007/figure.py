"""Render the registered orientation difference and both models."""
import json
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
f = json.loads((root / "forecasts.json").read_text())
s = json.loads((root / "scores.json").read_text())
keys = list(f)
fig, ax = plt.subplots(figsize=(8.4,3.8),constrained_layout=True)
x = np.arange(len(keys))
ax.scatter(x,[f[k]["retained"]["difference"] for k in keys],
           s=110,marker="s",fc="none",ec="#1b6676",lw=2,label="Retained four-link record")
ax.scatter(x,[f[k]["factorized"]["difference"] for k in keys],
           s=80,marker="x",c="#b95327",lw=2,label="Factorized links")
ax.errorbar(x,[s[k]["difference"] for k in keys],yerr=.015,fmt="o",ms=4,capthick=1,
            capsize=5,color="#111111",label="Simulated reading ± decision tolerance")
ax.set_xticks(x,["Positive flux","Negative flux","Balanced flux","Real quadrature","Identity"])
ax.set_ylim(-.90,1.05)
ax.set_ylabel("Orientation-odd contrast per issue")
ax.set_title("Reversing the loop detects a four-link correlation",loc="left",fontweight="bold")
ax.axhline(0,color="#555555",lw=.7,zorder=-1)
ax.grid(axis="y",alpha=.18)
ax.spines[["right","top"]].set_visible(False)
ax.legend(frameon=False,fontsize=9,loc="upper right")
matplotlib.rcParams["svg.hashsalt"] = "law0007"
fig.savefig(sys.argv[1],format="svg",metadata={"Date":None})
