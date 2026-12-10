"""Agent B · PROBE-0021 · figure.svg from the score and the frozen forecast.

Usage: python3 figure.py [out.svg [score.json [held/forecast.json]]]     (run from this directory)

For each matched pair of holds: the quadrature-port dark fraction of the first member minus that of the second, from
recorded counts alone.  Blue = the six pairs of opposite field sign; grey ring = the two same-sign controls.  The
standard errors (about 0.002) are smaller than the markers.  Short dark tick = the shared signed forecast, frozen
before the reveal.  Dark line at zero = what every law of the unsigned Ramsey magnitude predicts for every pair.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0021"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
f = json.load(open(sys.argv[3] if len(sys.argv) > 3 else "held/forecast.json"))["models"]["candidate"]["settings"]
rows = []
for p, r in s["pairs"].items():
    a, b = r["members"]
    mag = (abs(r["ramsey_phase"][0]) + abs(r["ramsey_phase"][1])) / 2
    rows.append((r["kind_read_from_ramsey"] == "opposite", mag, p, r["quadrature"]["difference"], r["quadrature"]["se"], f[a]["dark_quadrature"] - f[b]["dark_quadrature"]))
rows.sort(key=lambda r: (not r[0], r[1]))
fig, ax = plt.subplots(figsize=(7.6, 4.6), gridspec_kw={"left": 0.3, "right": 0.97, "top": 0.76, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=INK, lw=1.6, zorder=1)
ys = list(range(len(rows)))[::-1]
for y, (opp, mag, p, d, se, fc) in zip(ys, rows):
    ax.plot([fc, fc], [y - 0.3, y + 0.3], color=INK, lw=2.2, zorder=4)
    ax.plot([d - se, d + se], [y, y], color=BLUE if opp else MUTED, lw=3.2, solid_capstyle="round", zorder=3)
    ax.plot([d], [y], "o", ms=8, mfc=BLUE if opp else "#ffffff", mec=BLUE if opp else MUTED, mew=2, zorder=5)
    ax.text(0.172, y, ("%+.4f, %+.1f SE" % (d, d / se)).replace("-", "−"), va="center", ha="left", color=INK, fontsize=8.5)
ax.set_yticks(ys)
ax.set_yticklabels(["%s, |φ| = %.2f rad%s" % (p, mag, "" if opp else ", same sign") for opp, mag, p, d, se, fc in rows], color=INK)
ax.axhline(1.5, color=GRID, lw=1)
ax.set_xlim(-0.16, 0.26)
ax.set_xticks([-0.15, -0.1, -0.05, 0, 0.05, 0.1, 0.15])
ax.set_ylim(-0.7, len(rows) - 0.3)
ax.set_xlabel("quadrature dark fraction, first member minus second", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="", color=BLUE, ms=7, label="pair of opposite field sign"),
           plt.Line2D([], [], marker="o", ls="", color=MUTED, mfc="#ffffff", mew=2, ms=7, label="same-sign control pair"),
           plt.Line2D([], [], marker="|", ls="", color=INK, ms=11, mew=2.2, label="shared signed forecast"),
           plt.Line2D([], [], color=INK, lw=1.6, label="every sign-blind law: zero")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0021 · Do matched holds of opposite field sign give the same echo?", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
