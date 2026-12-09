"""Plot all three preregistered predictions and the nine upward-field run readouts."""
import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt": "LAW-0019-source-clock-slope", "font.size": 10})
fore = json.loads((root / "forecasts.json").read_text())
scores = json.loads((root / "up-evaluation.json").read_text())
with (root / "acquisition.csv").open() as f:
    cases = list(csv.DictReader(f))
x = np.array([1000 * float(r["gradient_pT_cm"]) / float(r["B_nT"]) for r in cases])
x -= x.mean()
order = np.argsort(x)
fig, ax = plt.subplots(figsize=(7.0,4.7))
for key, label, col, style in (("signed_height", "Signed height", "#1a6484", "-"),
                               ("equal_sampling", "Equal sampling", "#666666", ":"),
                               ("same_slope", "Unchanged slope", "#b3503a", "--")):
    y = [fore["models"][key]["centered_ppm"][r["run"]] for r in cases]
    ax.plot(x[order], np.asarray(y)[order], color=col, linestyle=style, label=label)
ax.scatter(x, scores["observed_centered_ppm"], label="Nine published upward-field runs",
           color="#161616", facecolor="white", zorder=3)
ax.set(xlabel="Centered field gradient divided by field (ppm/cm)",
       ylabel="Centered neutron/Hg frequency ratio (ppm)",
       title="One downward-field calibration transferred to reversed polarity")
ax.grid(alpha=.18)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(root / "figure.svg", metadata={"Date": None})
