"""Agent B · PROBE-0017 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Each clock pair's coefficient d = beta(a) - beta(b) divided by its standard uncertainty.  Filled blue = sign usable
under the frozen rule, drawn with +/- one standard deviation.  Hollow blue = magnitude only (the paper's sign
convention could not be reduced to the calibration's): drawn at +|z| and -|z|, joined.  Grey ring = the calibration
pair.  Dark line = the candidate, zero; dashed = the family-wise 99% limit.  The right column gives each pair's
uncertainty, which spans a factor of two hundred.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0017"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
NAMES = {"NIST-HCs-2018": "H / Cs, NIST 2018", "USNO-RbH-2013": "Rb / H, USNO 2013", "SYRTE-CsH-2013": "Cs / H, SYRTE 2013", "NIST-HgCs-2007": "Hg⁺ / Cs, NIST 2007",
         "JILA-SrCs-2008": "Sr / Cs, three laboratories 2008", "NIST-YbCs-2019": "Yb / Cs, NIST 2019", "PTB-SrCs-2020": "Sr / Cs, PTB 2020", "PTB-YbE3E2-2021": "Yb⁺ E3 / E2, PTB 2021"}

def sci(u):
    e = int(("%e" % u).split("e")[1])
    return "± %.1f × 10%s" % (u / 10 ** e, str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")))

c = s["calibration"]
rows = [("Rb / Cs, SYRTE 2012", c["z"], c["u"], "cal")] + [(NAMES[i], r["z"], r["u"], "signed" if r["sign_known"] else "magnitude") for i, r in s["held_out"].items()]
L = s["family_limit_99"]
fig, ax = plt.subplots(figsize=(7.6, 4.9), gridspec_kw={"left": 0.31, "right": 0.8, "top": 0.78, "bottom": 0.12})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=INK, lw=1.6, zorder=1)
for x in (-L, L):
    ax.axvline(x, color=INK2, lw=1.2, ls=(0, (4, 3)), zorder=1)
ys = list(range(len(rows)))[::-1]
for y, (name, z, u, kind) in zip(ys, rows):
    if kind == "magnitude":
        ax.plot([-abs(z), abs(z)], [y, y], color=BLUE, lw=1.6, zorder=3)
        ax.plot([-abs(z), abs(z)], [y, y], "o", ms=8, mfc="#ffffff", mec=BLUE, mew=2, zorder=5)
    else:
        col = BLUE if kind == "signed" else MUTED
        ax.plot([z - 1, z + 1], [y, y], color=col, lw=3.2 if kind == "signed" else 2.2, solid_capstyle="round", zorder=3)
        ax.plot([z], [y], "o", ms=8, mfc=BLUE if kind == "signed" else "#ffffff", mec=col, mew=2, zorder=5)
    ax.text(1.03, y, sci(u), transform=ax.get_yaxis_transform(), va="center", ha="left", color=INK, fontsize=8.5)
ax.text(1.03, len(rows) - 0.3, "uncertainty of d", transform=ax.get_yaxis_transform(), va="bottom", ha="left", color=INK2, fontsize=7.5)
ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], color=INK)
ax.axhline(len(rows) - 1.5, color=GRID, lw=1)
ax.set_xlim(-4, 4)
ax.set_ylim(-0.7, len(rows) - 0.05)
ax.set_xlabel("d divided by its standard uncertainty", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, label="held-out pair, sign usable, ±1 SD"),
           plt.Line2D([], [], marker="o", ls="-", lw=1.6, color=BLUE, mfc="#ffffff", ms=7, label="held-out pair, magnitude only: ±|z|"),
           plt.Line2D([], [], marker="o", ls="-", lw=2.2, color=MUTED, mfc="#ffffff", ms=7, label="calibration pair"),
           plt.Line2D([], [], color=INK2, lw=1.2, ls=(0, (4, 3)), label="family-wise 99% limit, eight pairs")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.8, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0017 · Do unlike clocks keep one rate ratio through the Sun's potential?", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
