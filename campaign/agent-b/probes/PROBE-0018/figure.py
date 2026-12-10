"""Agent B · PROBE-0018 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

delta = shadow diameter over the diameter a non-rotating point mass of the orbital mass-to-distance ratio would cast,
minus 1, with the papers' 68% bounds.  Blue = the three held-out readings; grey ring = the gas-dynamics mass of M87
(outside the decision).  Dark band = the candidate over all spins and inclinations; orange lines = the three rivals.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0018"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
NAMES = {"EHT-SgrA-VLTI-2022": "Sgr A*, mass from VLTI orbits", "EHT-SgrA-Keck-2022": "Sgr A*, mass from Keck orbits", "EHT-M87-stars-2019": "M87*, mass from stellar dynamics"}
g = s["not_in_the_decision"]["gas_dynamics_mass_of_M87"]
rows = [(NAMES[i], r["delta"], r["u_plus"], r["u_minus"], True) for i, r in s["held_out"].items()]
rows.append(("M87*, mass from gas dynamics", g["delta"], g["u_plus"], g["u_minus"], False))
fig, ax = plt.subplots(figsize=(7.6, 3.9), gridspec_kw={"left": 0.33, "right": 0.97, "top": 0.66, "bottom": 0.15})
fig.patch.set_facecolor("#ffffff")
lo, hi = s["candidate_band"]
ax.axvspan(lo, hi, color=INK, alpha=0.16, lw=0, zorder=0)
top = len(rows) - 0.35
for key, lab, ha, dx, dy in (("X", "exponential metric", "left", 0.012, 0.12), ("Q", "extremal charge", "center", 0.0, 0.42), ("D", "dark star", "center", 0.0, 0.12)):
    d = s["not_in_the_decision"]["rivals"][key]["delta"]
    ax.axvline(d, color=ORANGE, lw=2, zorder=1)
    ax.text(d + dx, top + dy, lab, color=INK2, fontsize=7.5, ha=ha, va="bottom")
ax.text((lo + hi) / 2, top + 0.72, "candidate", color=INK2, fontsize=7.5, ha="center", va="bottom")
ys = list(range(len(rows)))[::-1]
for y, (name, d, up, um, held) in zip(ys, rows):
    ax.plot([d - um, d + up], [y, y], color=BLUE if held else MUTED, lw=3.2 if held else 2.2, solid_capstyle="round", zorder=3)
    ax.plot([d], [y], "o", ms=8, mfc=BLUE if held else "#ffffff", mec=BLUE if held else MUTED, mew=2, zorder=5)
    lab = ("%+.2f ± %.2f" % (d, up) if up == um else "%+.2f +%.2f −%.2f" % (d, up, um)).replace("-", "−")
    ax.text(0.24 if held else d + up + 0.03, y, lab, va="center", ha="left", color=INK, fontsize=8.5)
ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], color=INK)
ax.axhline(0.5, color=GRID, lw=1)
ax.set_xlim(-0.62, 1.5)
ax.set_ylim(-0.6, top + 0.1)
ax.set_xlabel("δ, fractional deviation of the shadow diameter from the orbital forecast", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="held-out reading, 68% bounds"),
           plt.Line2D([], [], marker="o", ls="-", lw=2.2, color=MUTED, mfc="#ffffff", ms=7, label="not in the decision"),
           plt.Rectangle((0, 0), 1, 1, color=INK, alpha=0.16, lw=0, label="candidate, all spins"), plt.Line2D([], [], color=ORANGE, lw=2, label="rival")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.905), ncol=4, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.2)
fig.text(0.02, 0.93, "PROBE-0018 · Black hole shadows against the size forecast from orbits", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
