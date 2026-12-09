"""Draw the two frozen thermometer predictions and four published observations."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

score = json.loads(Path("score.json").read_text())
fig, ax = plt.subplots(figsize=(7.0,4.2))
matplotlib.rcParams['svg.hashsalt']='LAW-0022'
for idx, (label, color, marker, dx) in enumerate([
        ("Noise thermometer", "#15171a","o",0.),
        ("Floating island", "#007a72","s",-.14),
        ("Independent channels","#b74720","^",.14)]):
    ns=[]; temperatures=[]
    for item in score["measured"]:
        ns.append(item["N"]+dx)
        if idx==0:
            temperatures.append(item["thermometric_Tomega_mK"])
        else:
            model = ("floating", "independent")[idx-1]
            temperatures.append(item["models"][model]["predicted_Tomega_mK_from_Joule_power"])
    ax.scatter(ns,temperatures,color=color,marker=marker,s=58,label=label,zorder=3)
ax.set_xticks([2,3,4,5])
ax.set_xlabel("Number of ballistic electrical channels")
ax.set_ylabel("Island electronic temperature (mK)")
ax.set_title("An electrical power reading predicts a noise temperature",loc="left",fontsize=13)
ax.grid(axis="y",alpha=.25)
ax.legend(frameon=False,fontsize=9)
ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig("figure.svg",metadata={"Date":None})
