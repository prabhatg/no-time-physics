import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "bound-pair-80"
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
rows = json.loads((root / "result.json").read_text())["arms"]
fig, axes = plt.subplots(1, 3, figsize=(9, 3.3), layout="constrained")
for ax, key, label in zip(axes, ["ratio", "work", "rms"],
                          ["Moving / rest beat", "Switch work (J)", "RMS separation (sites)"]):
    for u, marker in [(3, "o"), (6, "^")]:
        selected = sorted((r for r in rows if r["L"] == 64 and r["delta"] == .02
                           and r["u"] == u and r["speed"] >= 0), key=lambda r: r["speed"])
        ax.plot([r["current"] for r in selected], [r[key] for r in selected],
                marker=marker, lw=1, label=f"u/J = {u}")
    ax.set(xlabel="Pair current (Ja/ℏ)", ylabel=label, xticks=[0, .2, .4])
    ax.grid(alpha=.2)
axes[0].axhline(1, color="black", ls=":", label="Uniform tag")
axes[0].legend(frameon=False, fontsize=8)
fig.savefig(root / "transfer.svg", metadata={"Date": None})
