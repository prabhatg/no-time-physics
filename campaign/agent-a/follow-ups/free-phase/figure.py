import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
data = json.loads((root / "result.json").read_text())
fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
for den, marker in [(12, "s"), (6, "^"), (3, "o")]:
    rows = [r for r in data["cases"] if r["width"] == 64 and r["pi_over_m"] == den and r["speed"] >= 0]
    ax.plot([r["speed"] for r in rows], [r["ratio"] for r in rows],
            marker=marker, label=f"Mixing angle π/{den}", lw=1)
v = np.linspace(0, .4, 101)
ax.plot(v, np.sqrt(1 - v*v), color="black", linestyle=":", label="Lorentz prediction")
ax.set(xlabel="Speed (sites per update layer)", ylabel="Moving phase advance / rest phase advance",
       title="Two free phase clocks separate as speed increases", xticks=[0, .1, .2, .3, .4])
ax.grid(alpha=.2)
ax.legend(frameon=False)
fig.savefig(root / "phase.png", dpi=130)
