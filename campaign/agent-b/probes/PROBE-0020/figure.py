"""Agent B · PROBE-0020 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json [calibration.json]]]     (run from this directory)

H0 from four one-step distance methods with the papers' uncertainties.  Blue = held-out reading; the hollow blue
marker is the one whose paper gives a statistical uncertainty only.  Dark band = the sound-horizon ruler (candidate),
orange band = the distance ladder (rival), each +/- one standard deviation.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0020"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
cal = json.load(open(sys.argv[3] if len(sys.argv) > 3 else "inputs/calibration.json"))["calibrations"]
NAMES = {"MASER-2020": "Water megamasers, six galaxies", "LENS-latest": "Lens time delays, eleven quasars", "SIREN-GW170817": "Neutron-star merger with its jet",
         "SNII-2024": "Type II supernovae, ten"}
rows = [(NAMES[i], r["H0"], r["u_plus"], r["u_minus"], r["statistical_only"]) for i, r in s["held_out"].items()]
fig, ax = plt.subplots(figsize=(7.6, 3.7), gridspec_kw={"left": 0.33, "right": 0.97, "top": 0.7, "bottom": 0.16})
fig.patch.set_facecolor("#ffffff")
for key, col, a in (("ruler", INK, 0.2), ("ladder", ORANGE, 0.2)):
    v, u = float(cal[key]["H0"]), float(cal[key]["u"])
    ax.axvspan(v - u, v + u, color=col, alpha=a, lw=0, zorder=0)
    ax.axvline(v, color=col, lw=1.8, zorder=1)
top = len(rows) - 0.4
ax.text(67.4, top + 0.08, "ruler", color=INK2, fontsize=7.5, ha="center", va="bottom")
ax.text(73.04, top + 0.08, "ladder", color=INK2, fontsize=7.5, ha="center", va="bottom")
ys = list(range(len(rows)))[::-1]
for y, (name, h, up, um, stat) in zip(ys, rows):
    ax.plot([h - um, h + up], [y, y], color=BLUE, lw=3.2, solid_capstyle="round", zorder=3)
    ax.plot([h], [y], "o", ms=8, mfc="#ffffff" if stat else BLUE, mec=BLUE, mew=2, zorder=5)
    lab = "%.1f ± %.1f" % (h, up) if up == um else "%.1f +%.1f −%.1f" % (h, up, um)
    ax.text(h + up + 0.3, y, lab + (" stat." if stat else ""), va="center", ha="left", color=INK, fontsize=8.5)
ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], color=INK)
ax.set_xlim(63, 82.5)
ax.set_ylim(-0.6, top + 0.1)
ax.set_xlabel("H₀, km s⁻¹ Mpc⁻¹", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="one-step reading"),
           plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, mfc="#ffffff", ms=7, label="statistical uncertainty only"),
           plt.Rectangle((0, 0), 1, 1, color=INK, alpha=0.2, lw=0, label="sound-horizon ruler, ±1 SD"), plt.Rectangle((0, 0), 1, 1, color=ORANGE, alpha=0.2, lw=0, label="distance ladder, ±1 SD")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.915), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.94, "PROBE-0020 · The expansion rate read by four one-step distance methods", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
