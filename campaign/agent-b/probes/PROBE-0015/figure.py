"""Agent B · PROBE-0015 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json [calibration.json]]]     (run from this directory)

Proton charge radius from seven electron-based determinations, each with one standard deviation.  Blue = held out.
Dark line = the candidate calibration (muonic hydrogen, 2013); orange band = the rival (CODATA 2010), +/- one SD.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0015"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
cal = json.load(open(sys.argv[3] if len(sys.argv) > 3 else "inputs/calibration.json"))
NAMES = {"Beyer-2017": "H 2S–4P, Garching 2017", "Fleurbaey-2018": "H 1S–3S, Paris 2018", "Bezginov-2019": "H Lamb shift, York 2019", "Grinin-2020": "H 1S–3S, Garching 2020",
         "Brandt-2022": "H 2S–8D, Colorado 2022", "Xiong-2019": "e–p scattering, PRad 2019", "Mihovilovic-2021": "e–p radiative tail, Mainz 2021"}
rows = [(NAMES[i], r["value_fm"], r["u_fm"], r["class"]) for i, r in s["sources"].items()]
fig, ax = plt.subplots(figsize=(7.6, 4.4), gridspec_kw={"left": 0.3, "right": 0.97, "top": 0.78, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
rv, ru = float(cal["rival"]["value_fm"]), float(cal["rival"]["u_fm"])
ax.axvspan(rv - ru, rv + ru, color=ORANGE, alpha=0.2, lw=0, zorder=0)
ax.axvline(rv, color=ORANGE, lw=1.8, zorder=1)
ax.axvline(float(cal["candidate"]["value_fm"]), color=INK, lw=1.8, zorder=1)
ys = list(range(len(rows)))[::-1]
for y, (name, v, u, k) in zip(ys, rows):
    ax.plot([v - u, v + u], [y, y], color=BLUE, lw=3.2, solid_capstyle="round", zorder=3)
    ax.plot([v], [y], "o", ms=8, mfc=BLUE, mec=BLUE, mew=2, zorder=5)
    ax.text(0.9165, y, ("%.4f ± %.4f" if u < 0.0097 else "%.3f ± %.3f") % (v, u), va="center", ha="left", color=INK, fontsize=8.5)
ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], color=INK)
ax.axhline(1.5, color=GRID, lw=1)
ax.text(0.7965, len(rows) - 0.45, "hydrogen spectroscopy", fontsize=7.5, color=INK2, va="bottom")
ax.text(0.7965, 1.42, "electron scattering", fontsize=7.5, color=INK2, va="top")
ax.set_xlim(0.796, 0.945)
ax.set_ylim(-0.7, len(rows) - 0.05)
ax.set_xlabel("proton charge radius, fm", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="held-out determination, ±1 SD"),
           plt.Line2D([], [], color=INK, lw=1.8, label="candidate: muonic hydrogen, 0.84087(39)"),
           plt.Rectangle((0, 0), 1, 1, color=ORANGE, alpha=0.2, lw=0, label="rival: CODATA 2010, 0.8775(51)")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0015 · The proton's size read with electrons, against two calibrations", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
