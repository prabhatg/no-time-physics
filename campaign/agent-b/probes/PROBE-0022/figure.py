"""Agent B · PROBE-0022 · figure.svg from the score.  Written before the pairs were issued; tried on public rehearsal scores.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

For each registered pair: z = (dark fraction of the first member - dark fraction of the second) / standard error, in the
registered port (blue) and the quadrature port (orange).  A response that depends on the total alone gives zero.
Pairs are grouped by contrast; each group carries its chi-square K and limit.  Count-only: no calibration enters.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0022"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
ORDER = [("count", ["P1", "P2"]), ("size", ["P3", "P4"]), ("order", ["P5", "P6", "P9"]), ("control", ["P7", "P8"])]
comp = lambda c: " | ".join("[" + ",".join(map(str, x)) + "]" for x in c)
rows, y = [], 0.0
for kind, names in ORDER:
    rows.append(("head", kind, y))
    y -= 0.85
    for p in names:
        rows.append(("pair", p, y))
        y -= 1.0
    y -= 0.35
zmax = max(abs(s["pairs"][p][port]["z"]) for p in s["pairs"] for port in ("registered", "quadrature"))
span = max(5.0, 1.12 * zmax)
fig, ax = plt.subplots(figsize=(7.6, 5.4), gridspec_kw={"left": 0.25, "right": 0.97, "top": 0.82, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
ax.axvline(0, color=INK, lw=1.8, zorder=1)
ticks, labels = [], []
for kind, name, yy in rows:
    if kind == "head":
        c = s["contrasts"][name]
        word = {"count": "count", "size": "size", "order": "order", "control": "controls (gate)"}[name]
        beyond = c["chi2"] > c["limit"]
        ax.text(-span, yy, "%s: K = %s on %d, limit %.2f — %s" % (word, ("%.1f" if c["chi2"] < 1000 else "%.0f") % c["chi2"], c["dof"], c["limit"], "beyond" if beyond else "within"),
                fontsize=8.5, color=INK, weight="bold" if beyond else "normal", va="center", ha="left")
        continue
    rec = s["pairs"][name]
    for port, col, dy in (("registered", BLUE, 0.16), ("quadrature", ORANGE, -0.16)):
        z = rec[port]["z"]
        ax.plot([0, z], [yy + dy, yy + dy], color=col, lw=3.2, solid_capstyle="round", zorder=3)
        ax.plot([z], [yy + dy], "o", ms=7, mfc=col, mec="#ffffff", mew=1.5, zorder=5)
    ticks.append(yy)
    labels.append("%s  %s" % (name, comp(rec["compositions"])))
ax.set_yticks(ticks)
ax.set_yticklabels(labels, color=INK)
ax.set_xlim(-span, span)
ax.set_ylim(y + 0.6, 0.6)
if span > 12:
    ax.set_xscale("symlog", linthresh=5)
    ax.set_xlim(-span, span)
ax.set_xlabel("z of the difference in dark fraction, first member minus second" + ("\n(linear to ±5, then logarithmic)" if span > 12 else ""), color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=BLUE, ms=7, mec="#ffffff", label="registered port"),
           plt.Line2D([], [], marker="o", ls="-", lw=3.2, color=ORANGE, ms=7, mec="#ffffff", label="quadrature port")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.935), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.8, columnspacing=1.4)
fig.text(0.02, 0.955, "PROBE-0022 · Same total, different grouping: call %s" % s.get("call", "pending"), fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
