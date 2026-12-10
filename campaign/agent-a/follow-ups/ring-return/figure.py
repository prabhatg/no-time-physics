import csv
import gzip
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "issue82"
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
arms = json.loads((root / "scores.json").read_text())["arms"]
with gzip.open(root / "marker.csv.gz", "rt") as stream:
    trace = [r for r in csv.DictReader(stream) if r["u"]=="3" and r["width"]=="0.06" and r["direction"]=="1"]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 3.4), layout="constrained")
for key, label in [("home","Home window"), ("antipode","Opposite window")]:
    ax.plot([int(r["t"]) for r in trace], [float(r[key]) for r in trace], label=label)
primary = [a for a in arms if a["width"]==.06 and a["direction"]==1]
peak = primary[0]["marker"]
ax.scatter([peak["crest"]], [peak["return_home"]], color="black", s=20, label="Recorded return")
ax.set(xlabel="Model time (ℏ/J)", ylabel="Probability", title="Weaker binding, outward launch")
ax.legend(frameon=False)
for width, symbol in [(.06,"o"),(.09,"s")]:
    chosen = [a for a in arms if a["width"]==width and a["direction"]==1]
    bx.scatter([a["u"] for a in chosen], [100*(a["D"]-1) for a in chosen], marker=symbol, label=f"Momentum width {width}")
bx.axhline(0, color="black", ls=":", label="Common-rate prediction")
bx.set(xticks=[3,6], xlim=(2,7), ylim=(-.2,2.8), xlabel="Binding strength (u/J)", ylabel="Relative gain over rest (%)", title="Two tags read at home")
bx.legend(frameon=False, fontsize=8)
fig.savefig(root / "return.svg", metadata={"Date": None})
