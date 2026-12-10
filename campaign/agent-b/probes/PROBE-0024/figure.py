"""Agent B · PROBE-0024 · figure.svg from the score and the readings file.

Usage: python3 figure.py [out.svg [score.json [inputs/readings.json]]]     (run from this directory)

The coefficient alpha-hat implied by each registered paper, alpha-hat = epsilon / (2 beta^2).  Blue = the one reading
scored under the frozen rules, with +/- 1 standard uncertainty.  Grey brackets = papers that state only an upper
bound; they are recorded and not scored.  The dark line is the candidate, zero.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0024"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, MUTED = "#191919", "#666666", "#e7e7e7", "#257de0", "#8c8c8c"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
BOUNDS = {"TSR-2003": 2.2e-7, "TSR-2007-FAST": 8.4e-8}          # as stated in the sources named in the readings file
ROWS = [("TSR-2003", "Heidelberg 2003, β = 0.064"), ("TSR-2007-FAST", "Heidelberg 2007, β = 0.064 and 0.030"), ("ESR-2009", "Darmstadt 2009, β = 0.338"), ("ESR-2014", "Darmstadt 2014, β = 0.338")]
imp = s["not_in_the_decision"]["alpha_hat_implied_by_each_reading"]
fig, ax = plt.subplots(figsize=(7.6, 3.6), gridspec_kw={"left": 0.36, "right": 0.97, "top": 0.74, "bottom": 0.17})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=INK, lw=1.8, zorder=1)
ys = list(range(len(ROWS)))[::-1]
for y, (i, name) in zip(ys, ROWS):
    if i in imp:
        a, u = imp[i]["alpha_hat"] * 1e8, imp[i]["u"] * 1e8
        ax.plot([a - u, a + u], [y, y], color=BLUE, lw=3.2, solid_capstyle="round", zorder=3)
        ax.plot([a], [y], "o", ms=8, mfc=BLUE, mec="#ffffff", mew=2, zorder=5)
        ax.text(a + u + 0.8, y, "%.1f ± %.1f" % (a, u), va="center", ha="left", fontsize=8.5, color=INK)
    elif i in BOUNDS:
        b = BOUNDS[i] * 1e8
        ax.plot([-b, b], [y, y], color=MUTED, lw=2, zorder=2)
        for x in (-b, b):
            ax.plot([x, x], [y - 0.16, y + 0.16], color=MUTED, lw=2, zorder=2)
        ax.text(b + 0.8, y, "bound only, |α̂| ≤ %.1f" % b, va="center", ha="left", fontsize=8.5, color=INK2)
    else:
        ax.text(0.8, y, "bound on the fourth-order term only", va="center", ha="left", fontsize=8.5, color=INK2)
ax.set_yticks(ys)
ax.set_yticklabels([r[1] for r in ROWS], color=INK)
ax.set_xlim(-26, 44)
ax.set_ylim(-0.6, len(ROWS) - 0.4)
ax.set_xlabel("coefficient α̂ implied, in units of 10⁻⁸ (zero = the candidate)", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, mec="#ffffff", label="scored reading, ±1 standard uncertainty"),
           plt.Line2D([], [], color=MUTED, lw=2, label="stated bound, recorded and not scored"),
           plt.Line2D([], [], color=INK, lw=1.8, label="candidate: ν_a ν_p = ν_1 ν_2")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.92), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.8, columnspacing=1.4)
fig.text(0.02, 0.94, "PROBE-0024 · One of five readings could be scored: unresolved", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
