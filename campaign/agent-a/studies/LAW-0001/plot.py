"""Plot the two primary issued-denominator marginals with the registered uncertainties."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot(folder, output):
    forecast = json.loads((folder / "forecast.json").read_text())
    score = json.loads((folder / "score.json").read_text())
    cases = ["overlap1", "overlap04", "overlap0"]
    positions = np.arange(len(cases))
    measured = np.array([score["response_corrected_dark_and_recoil"][k] for k in cases])
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.3), constrained_layout=True)
    for j, ax in enumerate(axes):
        for model, color, dash in (("coherent", "#216376", "-"), ("fixed", "#ad4d23", "--")):
            values = []
            for k in cases:
                p = np.array(forecast[model]["central"][k]["physical_port_by_recoil"])
                values.append(p[1, :].sum() if j == 0 else p[:, 1].sum())
            ax.plot(positions, values, dash, color=color, linewidth=2,
                    label="Coherent record" if model == "coherent" else "Fixed record")
        uncertainty = np.array(forecast["coherent"]["corrected_standard_errors"][:6]).reshape(3,2)
        ax.errorbar(positions, measured[:,j], uncertainty[:,j], fmt="o", color="#171717",
                    capsize=5, ms=5, label="Simulated reading ±1 SD", zorder=5)
        ax.set_xticks(positions, ["1", "0.4", "0"])
        ax.set_xlabel("Calibrated real pointer overlap")
        ax.set_title(["Negative-port probability", "One-quantum recoil probability"][j], loc="left")
        ax.grid(axis="y", alpha=.23)
        ax.spines[["top","right"]].set_visible(False)
        ax.set_ylim(-.004 if j == 0 else -.0012, .072 if j == 0 else .017)
    axes[0].set_ylabel("Probability per issued trial")
    axes[1].legend(loc="upper left",frameon=False,fontsize=9)
    fig.suptitle("The fixed-record rule survives at orthogonal overlap", x=.035, ha="left",
                 fontsize=15, fontweight="bold")
    matplotlib.rcParams["svg.hashsalt"] = "law0001"
    fig.savefig(output,format="svg",metadata={"Date":None})
    plt.close(fig)


if __name__ == "__main__":
    import sys
    plot(Path(__file__).resolve().parent, sys.argv[1])
