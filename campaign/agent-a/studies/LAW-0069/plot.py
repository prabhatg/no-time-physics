"""Plot the precommitted optical contrast against the opened targets."""

import argparse
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def render(predictions, vault, filename):
    mpl.rcParams.update({"svg.hashsalt": "LAW-0069", "svg.fonttype": "none", "font.size": 11})
    calls = predictions["grids"]["0.5"]["cases"]
    keys = sorted(vault["targets"])
    targets = [1000 * vault["targets"][key]["signal"]["odd"] for key in keys]
    odd = [1000 * calls[key]["odd"] for key in keys]
    bound = 1.05 * max(map(abs, targets))
    fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
    ax.plot([-bound, bound], [-bound, bound], ls="--", color="#7d8792", label="Exact agreement")
    ax.scatter(targets, [0] * len(keys), marker="x", color="#a64b24", s=19, label="Energy only")
    ax.scatter(targets, odd, color="#184d76", s=21, alpha=0.85, label="Local current rule")
    ax.set(xlabel="Sealed continuum angle contrast (mrad)",
           ylabel="Frozen angle contrast (mrad)",
           title="Opposite circulation at equal energy",
           xlim=(-bound, bound), ylim=(-bound, bound), aspect="equal")
    ax.legend(loc="upper left", fontsize=9, edgecolor="#e0e4e8")
    ax.grid(color="#e2e5e9", linewidth=0.65)
    ax.set_axisbelow(True)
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
    render(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()), args.figure)
