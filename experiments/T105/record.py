"""Small deterministic output and plotting routines."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
matplotlib.rcParams["svg.hashsalt"] = "gauge2026"

def write(name, rows):
    with (ROOT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: format(v, ".13g") if isinstance(v, (float, np.floating)) else v for k, v in row.items()})

def checks(items):
    write("checks.csv", [dict(test=name, measured=float(val), requirement=bound, passed=bool(ok))
                         for name,val,bound,ok in items])

def plot(x, ys, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(6.8, 3.6), layout="constrained")
    for offset, (label, values) in enumerate(ys.items()):
        ax.plot(x, values, ["o-", "s--", "^:", "x-."][offset % 4], label=label, linewidth=1.7)
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.grid(alpha=.2)
    ax.legend(frameon=False, fontsize=9)
    fig.savefig(ROOT / "figure.svg", metadata={"Date":None})
    plt.close(fig)
