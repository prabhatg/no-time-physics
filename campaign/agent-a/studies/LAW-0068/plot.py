"""Render the signed angular comparison using the frozen forecasts."""

import argparse
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np


def plot(predictions, vault, filename):
    mpl.rcParams.update({"svg.hashsalt": "LAW-0068", "font.size": 11, "svg.fonttype": "none"})
    held = sorted(vault, key=lambda case: vault[case]["angle"])
    calls = predictions["grids"]["0.5"]["cases"]
    target = np.array([vault[case]["angle"] for case in held]) * 1000
    span = [-11, 11]
    fig, ax = plt.subplots(figsize=(7.2, 4.8), layout="constrained")
    ax.plot(span, span, color="#787e87", ls="--", lw=1, label="Exact agreement")
    for model, label, color, marker in (
        ("spin_two", "Spin-two control", "#1d4e80", "o"),
        ("lapse", "Lapse only", "#9b4c20", "s"),
        ("scalar", "Universal conformal scalar", "#407756", "^"),
    ):
        forecast = np.array([calls[case]["angles"][model] for case in held]) * 1000
        ax.scatter(target, forecast, label=label, s=22, alpha=0.85, color=color, marker=marker)
    ax.set(xlim=span, ylim=span, xlabel="Sealed weak-field target (mrad)",
           ylabel="Frozen signed deflection (mrad)", title="LAW-0068 optical holdout")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(color="#e2e5e9", lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", fontsize=8.5, framealpha=1, edgecolor="#e2e5e9")
    fig.savefig(filename, metadata={"Date": None})
    plt.close(fig)
    lines = filename.read_text().splitlines()
    filename.write_text("\n".join(line.rstrip() for line in lines) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("figure", type=Path)
    args = parser.parse_args()
    plot(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()), args.figure)
