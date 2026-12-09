"""Render the two independent instrument comparisons from archived CSV rows."""
import csv
import json
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
source=root/"experiments"
def rows(path):
    with path.open() as table:
        return list(csv.DictReader(table))
cases={r["label"]:r for r in json.loads((source/"T379/design.json").read_text())["cases"]}
clocks=sorted((cases[r["trial"]]["v"],float(r["reading"])) for r in rows(source/"T379/measurements.csv") if r["status"]=="read")
bonds={r["case"]:r for r in rows(source/"G457/readings.csv") if r["status"]=="returned"}
plt.rcParams.update({"svg.fonttype":"none","svg.hashsalt":"b157-fig","font.size":10,"axes.spines.top":False,"axes.spines.right":False})
fig,(clock,rod)=plt.subplots(1,2,figsize=(9.4,3.7),layout="constrained")
clock.axhline(0,color="#555555",linestyle="--",lw=1,label="Universal common rate")
clock.scatter(*zip(*clocks),color="#194e80",s=45,label="Two simulated matter clocks",zorder=3)
clock.set(title="Same reunion path",xlabel="Signed outward velocity (cells per update)",ylabel="Normalized rate B minus rate A")
clock.legend(frameon=False,loc="lower left",fontsize=8)
order=["soft","reference","firm"]
spans=[float(bonds[k]["marked_span"]) for k in order]
rod.scatter(spans,range(3),s=55,color="#9a4819",zorder=3)
for i,val in enumerate(spans):
    rod.text(val,i+.13,f"{val:.6f}",ha="center",va="bottom",fontsize=9)
rod.set(yticks=range(3),yticklabels=["Soft bond","Reference bond","Firm bond"],ylim=(-.4,2.6),xlim=(3.46,4.0),xlabel="Independently marked span (model length units)",title="Same charge and spin clock readings")
rod.grid(axis="x",alpha=.2)
clock.grid(axis="y",alpha=.2)
fig.savefig(Path(__file__).with_name("clock-and-ruler.svg"),metadata={"Date":None})
