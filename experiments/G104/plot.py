"""Recreate the response figure from the readout and the frozen rival."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from tables import read

matplotlib.rcParams.update({"svg.hashsalt": "G104-detector", "font.size": 10})


def main(folder):
    obs = read(folder / "pair_observations.csv")
    sections = ["orthogonal", "diagonal", "rotated", "late", "whole_period"]
    labels = ["0° / 90°", "45° / 135°", "22.5° / 112.5°", "0° / 90°\nlater phase", "0° / 90°\nfull period"]
    fig, (left, right) = plt.subplots(1, 2, figsize=(10.7, 4.1), layout="constrained",
                                     gridspec_kw={"width_ratios": [1.75, 1]})
    colors = {"scalar": "#4c4586", "tensor": "#087e79", "emission": "#bc643a"}
    x = np.arange(len(sections))
    for model, key, shift, legend in (("scalar", "common", -.16, "Breathing · common"),
                                      ("tensor", "differential", .16, "Tensor · differential")):
        vals = [1e3*float(next(r[key] for r in obs if r["case"] == case and r["model"] == model)) for case in sections]
        left.bar(x+shift, vals, .31, color=colors[model], label=legend)
    left.set_xticks(x, labels)
    left.tick_params(axis="x", labelsize=8)
    left.set_ylabel("Fractional round-trip response  ×  1000")
    left.set_title("Two arms at each orientation", loc="left", fontweight="bold")
    left.legend(frameon=False, loc="lower left", fontsize=8)
    left.set_ylim(-2.4, 1.7)
    f = read(folder / "forecast.csv")
    o = read(folder / "observations.csv")
    tests = ("calibration", "orthogonal", "whole_period")
    for values, field, name, offset, color, marker in ((o, "linear_fraction", "Null-geodesic reading", -.09, colors["tensor"], "o"),
                                                       (f, "instantaneous", "Emission-only rival", .09, colors["emission"], "D")):
        y = [1e3*float(next(row[field] for row in values if
                   (row["case"], row["model"], row["arm"]) == (k, "tensor", "x"))) for k in tests]
        right.scatter(np.arange(3)+offset, y, label=name, color=color, marker=marker)
    right.set_xticks(range(3), ("Calibration", "2 tiles", "8 tiles"))
    right.set_title("Finite travel on the x arm", loc="left", fontweight="bold")
    right.legend(frameon=False, loc="upper left", fontsize=8)
    right.set_ylim(-.35, 3.4)
    for axis in (left, right):
        axis.axhline(0, color="#444444", linewidth=.7)
        axis.spines[["right", "top"]].set_visible(False)
    fig.savefig(folder / "figure.svg", metadata={"Date":None, "Creator":"G104 plot.py"})
    plt.close(fig)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--folder",type=Path,default=Path("."))
    main(parser.parse_args().folder)
