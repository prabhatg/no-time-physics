"""Plot the matched first reflection and the critical delayed return."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def branch_difference(case):
    result = []
    for mark in case["order"][:2]:
        row = case["observations"][mark]["outgoing"]
        result.append(float(F(row["left"][0])-F(row["right"][0])))
    return result


def plot(predictions, scores, destination):
    mpl.rcParams.update({"svg.hashsalt": "LAW-0072", "svg.fonttype": "none", "font.size": 10})
    cases = predictions["cases"]
    soft, stiff = scores["stiffness"][0]["members"]
    null = cases[scores["critical"][0]["member"]]
    fig, (left, right) = plt.subplots(1, 2, figsize=(8, 3.8), layout="constrained", sharey=True)
    steps = [1, 2]
    left.plot(steps, branch_difference(cases[soft]), "o-", color="#216183", label="Soft spring")
    left.plot(steps, branch_difference(cases[stiff]), "s-", color="#a64b24", label="Stiff spring")
    right.plot(steps, branch_difference(null), "o-", color="#216183", label="Stored-twist model")
    right.plot(steps, [float(F(null["memoryless"][mark])) for mark in null["order"][:2]],
               "x--", color="#9b512b", label="Memoryless model")
    for panel, title in ((left,"Equal first echo energy"), (right,"First echo cancels")):
        panel.axhline(0, color="#a2a8ad", lw=0.8)
        panel.grid(axis="y", color="#e3e7eb", lw=0.7)
        panel.set_axisbelow(True)
        panel.set(title=title, xticks=steps, xticklabels=["Initial kick", "Quiet event"])
        panel.legend(loc="lower left", fontsize=8, edgecolor="#e3e7eb")
    left.set_ylabel("Left minus right outgoing momentum")
    fig.suptitle("The junction returns angular momentum after the input stops")
    fig.savefig(destination, metadata={"Date": None})
    plt.close(fig)
    destination.write_text("\n".join(line.rstrip() for line in destination.read_text().splitlines())+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("score", type=Path)
    parser.add_argument("figure", type=Path)
    args = parser.parse_args()
    plot(json.loads(args.predictions.read_text()), json.loads(args.score.read_text()), args.figure)
