"""Plot the retained primary single-ray null and reciprocal distinction."""

import argparse
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def make_plot(predictions, score, output):
    pair = next(pair["members"] for pair in score["pairs"] if not pair["both_angle_traces_distinguish"])
    near, far = [predictions["cases"][pair[station]] for station in ("near", "far")]
    mpl.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "LAW-0070", "font.size": 10})
    fig, panels = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True, layout="constrained")
    for ax, station in zip(panels, ("near", "far"), strict=True):
        forward, reverse = [], []
        for n, f in zip(near["marks"], far["marks"], strict=True):
            a, b = near["observations"][n][station], far["observations"][f][station]
            forward.append(1000 * (a["plus_x"] - b["plus_x"]))
            reverse.append(1000 * (a["minus_x"] - b["minus_x"]))
        odd = [(a - b) / 2 for a, b in zip(forward, reverse, strict=True)]
        marks = range(len(forward))
        ax.plot(marks, forward, drawstyle="steps-mid", color="#1b5682", label="+x ray")
        ax.plot(marks, odd, drawstyle="steps-mid", color="#328151", ls="--", label="Reciprocal half-difference")
        ax.plot(marks, reverse, color="#a45a29", ls=":", lw=1.8, label="−x ray")
        ax.set(title=station.capitalize() + " station", xlabel="Witness mark order")
        ax.grid(color="#e3e6e9", lw=0.65)
        ax.set_axisbelow(True)
    panels[0].set_ylabel("Angle difference between routes (mrad)")
    panels[1].legend(loc="upper right", fontsize=8, edgecolor="#e3e6e9")
    fig.suptitle("A matched single ray can hide the route")
    fig.savefig(output, metadata={"Date": None})
    plt.close(fig)
    output.write_text("\n".join(line.rstrip() for line in output.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("predictions", type=Path)
    p.add_argument("score", type=Path)
    p.add_argument("figure", type=Path)
    args = p.parse_args()
    make_plot(json.loads(args.predictions.read_text()), json.loads(args.score.read_text()), args.figure)
