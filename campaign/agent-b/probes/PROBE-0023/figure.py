"""Agent B · PROBE-0023 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Ten published speeds of light, each as (reading - laser calibration) / combined uncertainty, with a bar of +/- 1.
Blue = a timed pulse; orange = no timed pulse (wave, resonator, band spectra, ratio of units).
Dashed lines = the two-sided family-wise 99% limit for ten readings.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0023"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
NAMES = {"UNITS-1907": "ratio of units, 1907", "MIRROR-1927": "rotating mirror, 1927", "MIRROR-1935": "rotating mirror, 1935", "SHUTTER-1941": "Kerr-cell shutter, 1941",
         "SHUTTER-1950": "Kerr-cell shutter, 1950", "RADIO-1949": "radar time of flight, 1949", "CAVITY-1950-NPL": "cavity, Teddington 1950",
         "CAVITY-1950-STANFORD": "cavity, Stanford 1950", "BANDS-1955": "band spectra, 1955", "INTERFEROMETER-1958": "microwave interferometer, 1958"}
PULSE = ("MIRROR-1927", "MIRROR-1935", "SHUTTER-1941", "SHUTTER-1950", "RADIO-1949")
ids = sorted(s["held_out"], key=lambda i: (s["held_out"][i]["year"], i))
lim, z = s["family_limit_99_for_ten"], s["candidate"]["z"]
fig, ax = plt.subplots(figsize=(7.6, 4.9), gridspec_kw={"left": 0.29, "right": 0.68, "top": 0.8, "bottom": 0.12})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=INK, lw=1.8, zorder=1)
for x in (-lim, lim):
    ax.axvline(x, color=INK2, lw=1, ls=(0, (4, 3)), zorder=1)
ys = list(range(len(ids)))[::-1]
for y, i in zip(ys, ids):
    c = BLUE if i in PULSE else ORANGE
    ax.plot([z[i] - 1, z[i] + 1], [y, y], color=c, lw=3.2, solid_capstyle="round", zorder=3)
    ax.plot([z[i]], [y], "o", ms=8, mfc=c, mec="#ffffff", mew=2, zorder=5)
    h = s["held_out"][i]
    u = h["u"]
    fmt = "%.2f ± %.2f" if u < 1 else "%.1f ± %.1f" if u < 10 and h["value"] != round(h["value"]) else "%.0f ± %.0f"
    ax.text(1.03, y, fmt % (h["value"], u), va="center", ha="left", color=INK, fontsize=8.5, transform=ax.get_yaxis_transform())
    ax.text(1.78, y, ("%+.2f" % z[i]).replace("-", "−"), va="center", ha="right", color=INK, fontsize=8.5, transform=ax.get_yaxis_transform())
ax.text(1.03, len(ids) - 0.35, "reading, km/s", va="bottom", ha="left", color=INK2, fontsize=7.5, transform=ax.get_yaxis_transform())
ax.text(1.78, len(ids) - 0.35, "z", va="bottom", ha="right", color=INK2, fontsize=7.5, transform=ax.get_yaxis_transform())
ax.text(lim, len(ids) - 0.35, "limit", ha="center", va="bottom", fontsize=7.5, color=INK2)
ax.text(-lim, len(ids) - 0.35, "limit", ha="center", va="bottom", fontsize=7.5, color=INK2)
ax.set_yticks(ys)
ax.set_yticklabels([NAMES[i] for i in ids], color=INK)
ax.set_xlim(-9.6, 5.2)
ax.set_ylim(-0.9, len(ids) - 0.35)
ax.set_xlabel("(reading − laser calibration) / combined uncertainty", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, mec="#ffffff", label="timed pulse, ±1"),
           plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=ORANGE, ms=7, mec="#ffffff", label="no timed pulse, ±1"),
           plt.Line2D([], [], color=INK, lw=1.8, label="laser calibration, 299 792.458 km/s"),
           plt.Line2D([], [], color=INK2, lw=1, ls=(0, (4, 3)), label="family-wise 99%% limit, ±%.2f" % lim)]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.935), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.8, columnspacing=1.4)
fig.text(0.02, 0.955, "PROBE-0023 · Ten speeds of light against one laser calibration", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
