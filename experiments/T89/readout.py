"""Deterministic output and validation helpers; all probabilities are per row."""
import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
CFG = json.loads((ROOT / "inputs/fixture.json").read_text())
plt.rcParams.update({"svg.hashsalt": "physics-b25", "font.size": 10, "svg.fonttype": "none"})


def save(rows):
    with (ROOT / "observations.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def plot(x, curves, xlabel, ylabel, title):
    fig, ax = plt.subplots(figsize=(7, 4.4), layout="constrained")
    for index, (label, values) in enumerate(curves.items()):
        style = ("-", "--", ":", "-.")[index % 4]
        marker = ("o", "s", "^", "+")[index % 4] if len(x) < 25 else None
        ax.plot(x, values, linestyle=style, marker=marker, label=label)
    ax.axhline(0, color="gray", lw=.7)
    ax.set(xlabel=xlabel, ylabel=ylabel, title=title)
    ax.legend(frameon=False)
    ax.grid(alpha=.16)
    fig.savefig(ROOT / "figure.svg", metadata={"Date": None})
    plt.close(fig)




def entropy(p):
    return -sum(x * math.log(x) for x in (p, 1-p) if x > 0)


def probability(bit, excited):
    return excited if bit else 1-excited


def mutual_information(joint):
    return sum(v * math.log(v / (sum(p for (i,_),p in joint.items() if i == h)
                                * sum(p for (_,j),p in joint.items() if j == b)))
               for (h,b),v in joint.items() if v > 0)


def require(ok, label):
    if not ok:
        raise ArithmeticError("Frozen criterion failed: " + label)
