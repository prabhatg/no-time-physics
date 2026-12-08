"""Plot published inverse-alpha determinations relative to the frozen Cs central value."""
import csv
import json
from decimal import Decimal as D
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

matplotlib.rcParams.update({"svg.hashsalt":"B42-lab-2026","font.size":10})
p = json.loads(Path("predictions.json").read_text())
xc = D(p["inverse_alpha_prediction_for_each_target"])
scale = D('1e9') / xc
with Path("targets.csv").open(newline="") as stream:
    targets = [r for r in csv.DictReader(stream) if r["observable"]=="inverse_alpha"]
data = [("Cs recoil (2018)", xc, D(p["u_inverse_alpha_prediction"]))]
data += [(lab,D(row["observed"]),D(row["u_observed"])) for lab,row in
         zip(("Rb recoil (2020)","Electron trap + QED (2023)"),targets,strict=True)]
fig, ax = plt.subplots(figsize=(7.2,2.9),layout="constrained")
ax.axvspan(-float(data[0][2]*scale),float(data[0][2]*scale),color="#E6EDF0")
for y,(label,center,err) in enumerate(data):
    ax.errorbar(float((center-xc)*scale),y,xerr=float(err*scale),fmt="o",capsize=4,color="#205A69")
ax.axvline(0,color="#73848C",lw=.8)
ax.set_yticks(range(len(data)),[d[0] for d in data])
ax.set_xlim(-.4,1.42)
ax.set_ylim(2.6,-.6)
ax.set_xlabel("Fractional shift in inverse fine-structure constant from Cs (ppb)")
ax.set_title("One caesium recoil calibration and two held determinations",loc="left",fontsize=12)
ax.spines[["top","right"]].set_visible(False)
fig.savefig("figure.svg",metadata={"Date":None,"Description":"Three inverse-alpha determinations and their published one-standard uncertainties. Caesium calibration is centered at zero."})
plt.close(fig)
