"""Render one matched recoil pair from the forecasts and the issued geometry."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def render(public, predictions, score, output):
    pair = score["pairs"][0]
    spec = {row["id"]: row for row in public["cases"]}
    mpl.rcParams.update({"svg.hashsalt": "LAW-0071", "svg.fonttype": "none", "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.2, 4.3), layout="constrained")
    curves = []
    for case_id, color in zip(pair["members"], ("#235d82", "#9a4829"), strict=True):
        case = predictions["cases"][case_id]
        values = [float(F(case["observations"][mark]["source"])) for mark in case["marks"]]
        mass = spec[case_id]["load_I"]
        curves.append(values)
        ax.plot(range(len(values)), values, "o-", ms=3, lw=1.5, color=color,
                label=f"Terminating inertia {mass}")
    geom = spec[pair["members"][0]]
    inertia, cell = F(geom["source_I"]), F(geom["cell_I"])
    decay = float((inertia - cell) / (inertia + cell))
    ax.plot(range(len(curves[0])), [float(geom["initial"])*decay**i for i in range(len(curves[0]))],
            color="#777982", ls="--", label="Open-guide forecast")
    ax.axvline(pair["first_return_rank"], color="#7c8b94", ls=":", label="First return to source")
    ax.set(title="Equal-energy echoes produce opposite first recoil",
           xlabel="Witness mark order", ylabel="Source angular momentum (model units)")
    ax.grid(color="#e4e7e9", lw=0.65)
    ax.set_axisbelow(True)
    ax.legend(fontsize=8.5, loc="lower right", edgecolor="#e1e4e8")
    fig.savefig(output, metadata={"Date": None})
    plt.close(fig)
    output.write_text("\n".join(line.rstrip() for line in output.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("public", type=Path)
    p.add_argument("predictions", type=Path)
    p.add_argument("score", type=Path)
    p.add_argument("figure", type=Path)
    args = p.parse_args()
    render(*(json.loads(path.read_text()) for path in (args.public, args.predictions, args.score)), args.figure)
