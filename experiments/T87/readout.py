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


def dwell(center, fixture):
    a, d, e = CFG["phase_A"], CFG["inner"], CFG["outer"]
    if fixture == "P":
        return [(center - d, .5), (center + d, .5)]
    if fixture == "Q":
        w = (1 - math.cos(d*a)) / (1 - math.cos(e*a))
        return [(center - e, w/2), (center, 1-w), (center + e, w/2)]
    return [(center, 1.)]








def require(ok, label):
    if not ok:
        raise ArithmeticError("Frozen criterion failed: " + label)
