"""Plot frozen envelopes and independently extracted high-minus-low clock contrasts."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def draw(data, out):
    plt.rcParams.update({"svg.hashsalt":"LAW-0027-contrast", "svg.fonttype":"none",
                         "font.family":"DejaVu Sans", "font.size":10})
    rows = []
    for key, name in (("kinetic_plus_stark","Kinetic + electric field"), ("stark_only","Electric field only")):
        rows.append((name, data["frozen_model_envelopes"][key], None, None, "#255387"))
    for pair in data.get("reader_pairs", []):
        rows.append((str(pair["high_reader"]) + " high / " + str(pair["low_reader"]) + " low",
                     pair["unknown_correlation_interval"], pair["independent_errors_interval"],
                     pair["central_D"], "#a74717"))
    fig, ax = plt.subplots(figsize=(8.3, 1.95+.46*len(rows)), layout="constrained")
    for i, (_, limits, independent, center, color) in enumerate(rows):
        lo, hi = [v*1e15 for v in limits]
        ax.plot([lo, hi], [i]*2, color=color, lw=6 if center is None else 2, solid_capstyle="butt")
        if independent is not None:
            ax.plot([v*1e15 for v in independent], [i]*2, color=color, lw=6, solid_capstyle="butt")
            ax.scatter(center*1e15, i, s=26, color="white", edgecolors=color, zorder=5)
    ax.axvline(0, color=".5", lw=.8, ls="--", zorder=-1)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlabel("High-speed minus low-speed fractional frequency shift (×10⁻¹⁵)")
    ax.set_title("Two aluminum clocks", loc="left", fontweight="bold")
    ax.grid(axis="x", color="#dadada", lw=.6)
    ax.spines[["top","right","left"]].set_visible(False)
    if data.get("reader_pairs"):
        foot = ("Blue shows frozen forecasts. Orange shows the measured contrast. "
                "Thin intervals allow unknown correlation. Thick intervals assume independent errors.")
    else:
        foot = "Blue shows frozen forecasts. A bounded two-endpoint contrast is unavailable from the accepted extraction."
    fig.text(.01, .005, foot, fontsize=8, wrap=True)
    fig.set_layout_engine("constrained", rect=(0, .065, 1, .935))
    fig.savefig(out, metadata={"Date":None,"Creator":"Agent A, Time in physics"})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    draw(json.loads(args.score.read_bytes()), args.output)
