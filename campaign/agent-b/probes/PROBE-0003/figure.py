"""Agent B · PROBE-0003 · figure.svg from the committed score, forecast and derived inputs.

Usage: python3 figure.py [out.svg [score.json forecast.json derived-inputs.json]]     (run from this directory)

Left: registered dark port of each blinded hold against the magnitude of its Ramsey phase.  Blue circle =
observed; orange bar = forecast from rho x Ramsey phase; grey diamond = real-part dephasing law.
Right: the echo phase read back from the registered and quadrature ports against rho x Ramsey phase
(wrapped to (-pi, pi]); filled = field forward, ring = field reversed; the line is equality.
"""
import json
import sys
import numpy as np
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0003"})
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#8c8c8c"
BLUE, ORANGE = "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
paths = sys.argv[2:5] if len(sys.argv) > 4 else ["score.json", "reveal/forecast.json", "prediction-inputs/derived-inputs.json"]
score, forecast, derived = (json.load(open(p)) for p in paths)
labels = score["labels"]
phase = {l: derived["point"][l + ":ramsey_phase"] for l in labels}

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.2, 4.4), gridspec_kw={"wspace": 0.24, "left": 0.07, "right": 0.985, "top": 0.78, "bottom": 0.14})
fig.patch.set_facecolor("#ffffff")
width = 0.035
for l in labels:
    x = abs(phase[l])
    ax.plot([x], [forecast["models"]["R2_real_part_dephasing"]["settings"][l]["dark"]], marker="D", ms=6.5, color=MUTED, mec="#ffffff", mew=1.5, ls="none", zorder=2)
    c = forecast["models"]["candidate"]["settings"][l]["dark"]
    ax.plot([x - width, x + width], [c, c], color=ORANGE, lw=2, zorder=3, solid_capstyle="round")
    ax.plot([x], [score["observed"][l]["dark"]], marker="o", ms=7.5, color=BLUE, mec="#ffffff", mew=1.6, ls="none", zorder=4)
ax.set_xlabel("magnitude of the Ramsey phase of the hold, rad", color=INK2)
ax.set_ylabel("registered dark-port fraction", color=INK2)
ax.set_title("Registered echo against the Ramsey reading", loc="left", fontsize=9.5, color=INK, pad=8)
ax.set_ylim(bottom=-0.006)
lim = 3.3
bx.plot([-lim, lim], [-lim, lim], color=AXIS, lw=1, zorder=1)
for l in labels:
    c = score["two_clocks"][l]
    x = float(np.angle(np.exp(1j * c["rho_times_ramsey_phase"])))
    y = x + c["difference_wrapped"]
    bx.plot([x, x], [y - c["port_se_of_phase"], y + c["port_se_of_phase"]], color=AXIS, lw=1, zorder=2)
    forward = score["field_sign_of_label"][l] > 0
    bx.plot([x], [y], marker="o", ms=7.5, color=BLUE if forward else "#ffffff", mec="#ffffff" if forward else BLUE, mew=1.6 if forward else 2, ls="none", zorder=3)
bx.set_xlim(-lim, lim)
bx.set_ylim(-lim, lim)
bx.set_xlabel("ρ̂ × Ramsey phase, wrapped, rad", color=INK2)
bx.set_ylabel("echo phase read from the two ports, rad", color=INK2)
bx.set_title("Two clocks on the same hold", loc="left", fontsize=9.5, color=INK, pad=8)
for a in (ax, bx):
    a.set_facecolor("#ffffff")
    a.grid(color=GRID, lw=1)
    a.set_axisbelow(True)
    for side in ("top", "right", "left"):
        a.spines[side].set_visible(False)
    a.spines["bottom"].set_color(AXIS)
    a.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ms=7.5, color=BLUE, mec="#ffffff", mew=1.6, ls="none", label="observed, field forward"),
           plt.Line2D([], [], marker="o", ms=7.5, color="#ffffff", mec=BLUE, mew=2, ls="none", label="observed, field reversed (right panel)"),
           plt.Line2D([], [], marker="_", ms=13, mew=2, color=ORANGE, ls="none", label="forecast from ρ̂ × Ramsey phase"),
           plt.Line2D([], [], marker="D", ms=6.5, color=MUTED, mec="#ffffff", mew=1.5, ls="none", label="real-part dephasing law")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.06, 0.915), ncol=4, frameon=False, labelcolor=INK2, handletextpad=0.4, columnspacing=1.4)
fig.text(0.012, 0.955, "PROBE-0003 · a Ramsey clock predicts the echo of a held record", color=INK, fontsize=11, fontweight="bold", va="center")
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"}) if out.endswith(".svg") else fig.savefig(out, dpi=110)
