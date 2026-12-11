"""Plot the pre-registered comparison and the exact input collisions."""
import json
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams["svg.hashsalt"] = "LAW-0058"
score = json.loads(Path(sys.argv[1]).read_text())
fig, (left, right) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
passes = score["joint_pass_counts"]
colors = ("#236a82", "#b37436", "#87939c")
for i, (model, label) in enumerate((("tagged", "Tagged"), ("pooled", "Pooled"), ("order", "Order only"))):
    left.bar([x + 0.23*(i-1) for x in range(2)],
             [passes[group][model] for group in ("primary", "pool")],
             width=0.2, label=label, color=colors[i])
left.set(title="Both clocks within 1%", ylabel="Passed runs", ylim=(0, 4.65))
left.set_xticks([0, 1], ["Primary · 4 issued", "Equal pool · 2 issued"])
left.set_yticks(range(5))
left.legend(frameon=False, loc="upper right")
for idx, key in enumerate(("density", "shape", "shared-clock")):
    pair = score["exact_record_pairs"][key]
    right.bar(idx - .12, 100 * pair["a_observed_fractional_change"], width=.22,
              color=colors[0], label="A · cycles" if idx == 0 else None)
    right.bar(idx + .12, 100 * pair["b_observed_fractional_change"], width=.22,
              color=colors[1], label="B · hazard" if idx == 0 else None)
right.set(title="Clock changes at identical tagged count", ylabel="Observed change (%)", ylim=(0, 19))
right.set_xticks(range(3), ["Density trade", "Shape change", "Shared bias"])
right.legend(frameon=False, loc="upper right")
for axis in (left, right):
    axis.grid(axis="y", alpha=.2)
    axis.spines[["top", "right"]].set_visible(False)
out = Path(sys.argv[2])
fig.savefig(out, metadata={"Date": None})
out.write_text("\n".join(line.rstrip() for line in out.read_text().splitlines()) + "\n")
