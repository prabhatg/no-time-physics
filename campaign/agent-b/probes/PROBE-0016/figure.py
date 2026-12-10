"""Agent B · PROBE-0016 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Each determination of the Boltzmann constant minus the acoustic calibration (LNE-17), in parts per million, with one
combined standard deviation.  Blue = the four held-out rows (dielectric-constant and Johnson-noise thermometry);
grey ring = the nine other acoustic rows, read before the freeze as controls; dark line = the candidate, zero.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0016"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
KIND = {"dielectric": "dielectric constant", "noise": "Johnson noise"}
rows = [("%s, %s" % (i, KIND[r["class"]]), r["difference_ppm"], r["combined_u_ppm"], True) for i, r in s["held_out"].items()]
rows += [("%s, acoustic" % i, r["difference_ppm"], r["combined_u_ppm"], False) for i, r in s["acoustic_controls_read_before_the_freeze"]["rows"].items()]
fig, ax = plt.subplots(figsize=(7.6, 5.6), gridspec_kw={"left": 0.31, "right": 0.97, "top": 0.82, "bottom": 0.1})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=INK, lw=1.6, zorder=1)
ys = list(range(len(rows)))[::-1]
for y, (name, d, u, held) in zip(ys, rows):
    ax.plot([d - u, d + u], [y, y], color=BLUE if held else MUTED, lw=3.2 if held else 2.2, solid_capstyle="round", zorder=3)
    ax.plot([d], [y], "o", ms=8, mfc=BLUE if held else "#ffffff", mec=BLUE if held else MUTED, mew=2, zorder=5)
    if held:
        ax.text(d + u + 0.4, y, ("%+.2f ± %.2f" % (d, u)).replace("-", "−"), va="center", ha="left", color=INK, fontsize=8.5)
ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], color=INK)
ax.axhline(len(rows) - 4.5, color=GRID, lw=1)
ax.text(-10.8, len(rows) - 0.45, "held out", fontsize=7.5, color=INK2, va="bottom")
ax.text(-10.8, len(rows) - 4.58, "acoustic controls, seen before the freeze", fontsize=7.5, color=INK2, va="top")
ax.set_xlim(-11, 11)
ax.set_ylim(-0.7, len(rows) - 0.05)
ax.set_xlabel("k minus the acoustic calibration, parts in 10⁶", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="held-out row, ±1 SD"),
           plt.Line2D([], [], marker="o", ls="-", lw=2.2, color=MUTED, mfc="#ffffff", ms=7, label="acoustic control, ±1 SD"),
           plt.Line2D([], [], color=INK, lw=1.6, label="candidate: the acoustic value")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=3, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0016 · The Boltzmann constant by three kinds of thermometer", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
