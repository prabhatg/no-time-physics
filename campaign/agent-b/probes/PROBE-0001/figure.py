"""Agent B · PROBE-0001 · figure.svg from the committed score and forecasts.

Usage: python3 figure.py [out.svg]     (run from this directory)

Left: registered echo, dark-port fraction per blinded setting.  Right: quadrature echo.
Blue circle = observed (response-corrected, issued denominator); orange bar = forecast from the
complex overlap (Agent B's sealed forecast); grey diamond = the rival named in the panel title.
Standard errors (at most 0.0011 left, 0.0017 right) are smaller than the markers.
"""
import json
import sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0001"})
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#8c8c8c"
BLUE, ORANGE = "#257de0", "#f47230"
NAMES = {"U-E": "erased", "U-K1": "kick 2.61 rad", "U-K2": "kick 1.42 rad", "U-D": "± 1.42 rad mixture", "U-K2q": "kick 1.42 rad + compensator",
         "U-Dq": "mixture + compensator", "P-E": "erased", "P-K": "kick −2.49 rad", "O-E": "orthogonal mark", "O-K": "orthogonal mark + kick"}
CLASSES = [("U", "|κ| ≈ 1"), ("P", "|κ| ≈ 0.4"), ("O", "|κ| ≈ 0")]

score = json.load(open("score.json"))
mine = json.load(open("reveal/forecast.json"))["models"]
rows = []
for cls, _ in CLASSES:
    labs = [l for l in score["labels"] if score["member_of_label"][l].startswith(cls)]
    rows += sorted(labs, key=lambda l: score["observed"][l]["dark"])
y = {lab: i for i, lab in enumerate(rows)}

fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.6), sharey=True, gridspec_kw={"wspace": 0.06, "left": 0.325, "right": 0.985, "top": 0.80, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
panels = [("dark", "R1_tomogram", "Registered echo · rival: tomogram-only rule", "dark-port fraction"),
          ("dark_quadrature", "R3_real_part", "Quadrature echo · rival: real-part rule", "dark-port fraction, active arm advanced by π/2")]
for ax, (key, rival, title, xlabel) in zip(axes, panels):
    ax.set_facecolor("#ffffff")
    for lab in rows:
        obs = score["observed"][lab][key]
        riv = mine[rival]["settings"][lab][key]
        cand = mine["candidate"]["settings"][lab][key]
        ax.plot([obs, riv], [y[lab]] * 2, color=AXIS, lw=1, zorder=1, solid_capstyle="round")
        ax.plot([riv], [y[lab]], marker="D", ms=6.5, color=MUTED, mec="#ffffff", mew=1.5, ls="none", zorder=2)
        ax.plot([cand, cand], [y[lab] - 0.3, y[lab] + 0.3], color=ORANGE, lw=2, zorder=3, solid_capstyle="round")
        ax.plot([obs], [y[lab]], marker="o", ms=7.5, color=BLUE, mec="#ffffff", mew=1.6, ls="none", zorder=4)
    ax.set_title(title, loc="left", fontsize=9.5, color=INK, pad=8)
    ax.set_xlabel(xlabel, color=INK2)
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(axis="x", colors=INK2, length=0)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(len(rows) - 0.5, -0.6)
axes[0].set_yticks(range(len(rows)))
axes[0].set_yticklabels(["%s · %s" % (lab, NAMES[score["member_of_label"][lab]]) for lab in rows], color=INK)
start = 0
for cls, text in CLASSES:
    n = sum(score["member_of_label"][l].startswith(cls) for l in rows)
    fig.text(0.012, axes[0].transData.transform((0, start + (n - 1) / 2))[1] / fig.bbox.height, text, color=INK2, fontsize=8.5, va="center", ha="left")
    if start:
        for ax in axes:
            ax.axhline(start - 0.5, color=GRID, lw=1)
    start += n
worst = max(rows, key=lambda l: abs(score["observed"][l]["dark"] - mine["R1_tomogram"]["settings"][l]["dark"]))
miss = abs(score["observed"][worst]["dark"] - mine["R1_tomogram"]["settings"][worst]["dark"])
axes[0].annotate("misses by %.3f" % miss, ((mine["R1_tomogram"]["settings"][worst]["dark"] + score["observed"][worst]["dark"]) / 2, y[worst]), xytext=(0, 5), textcoords="offset points", color=INK2, fontsize=8.5, ha="center")
wq = max(rows, key=lambda l: abs(score["observed"][l]["dark_quadrature"] - mine["R3_real_part"]["settings"][l]["dark_quadrature"]))
mq = abs(score["observed"][wq]["dark_quadrature"] - mine["R3_real_part"]["settings"][wq]["dark_quadrature"])
axes[1].annotate("misses by %.3f" % mq, ((mine["R3_real_part"]["settings"][wq]["dark_quadrature"] + score["observed"][wq]["dark_quadrature"]) / 2, y[wq]), xytext=(0, 5), textcoords="offset points", color=INK2, fontsize=8.5, ha="center")
handles = [plt.Line2D([], [], marker="o", ms=7.5, color=BLUE, mec="#ffffff", mew=1.6, ls="none", label="observed"),
           plt.Line2D([], [], marker="|", ms=11, mew=2, color=ORANGE, ls="none", label="forecast from the complex overlap κ̂"),
           plt.Line2D([], [], marker="D", ms=6.5, color=MUTED, mec="#ffffff", mew=1.5, ls="none", label="rival rule named in the panel title")]
fig.text(0.012, 0.845, "pointer tomogram", color=INK2, fontsize=8.5, va="center", ha="left")
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.32, 0.925), ncol=3, frameon=False, labelcolor=INK2, handletextpad=0.4, columnspacing=1.6)
fig.text(0.012, 0.955, "PROBE-0001 · identical pointer tomograms, different echoes", color=INK, fontsize=11, fontweight="bold", va="center")
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "figure.svg", metadata={"Date": None, "Creator": "figure.py"})
