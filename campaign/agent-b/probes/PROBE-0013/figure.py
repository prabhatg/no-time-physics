"""Agent B · PROBE-0013 · figure.svg from the score.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

z = (measured / 2021 reference - 1) / combined uncertainty for each of the 38 ratios, by the paper's ID.  Blue dot =
primary set; grey ring = a satellite ratio to INRIM that the authors call unreliable (scored only in the all-38 line).
Dark lines = the family-wise 99% limit for the 31 primary ratios.  Ratios beyond it are labelled.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0013"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED, BLUE = "#191919", "#666666", "#e7e7e7", "#8c8c8c", "#257de0"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
lim = s["sets"]["primary_31"]["family_limit_99"]
fig, ax = plt.subplots(figsize=(8.8, 4.5), gridspec_kw={"left": 0.075, "right": 0.985, "top": 0.78, "bottom": 0.13})
fig.patch.set_facecolor("#ffffff")
ax.axhline(0, color=GRID, lw=1.5, zorder=1)
for y in (lim, -lim):
    ax.axhline(y, color=INK, lw=1.4, zorder=2)
ax.axvline(12.5, color=GRID, lw=1)
for i in range(1, 39):
    r = s["ratios"][str(i)]
    flagged = r["flagged_unreliable_by_the_authors"]
    ax.plot([i, i], [0, r["z"]], color=MUTED if flagged else BLUE, lw=1.6, alpha=0.55, zorder=3)
    ax.plot([i], [r["z"]], "o", ms=7, mfc="#ffffff" if flagged else BLUE, mec=MUTED if flagged else BLUE, mew=1.8, zorder=4)
    if abs(r["z"]) > lim:
        left = i == 9                                     # keep this label clear of the markers to its right
        ax.annotate("%d  %s / %s" % (i, r["clock_1"], r["clock_2"]), (i, r["z"]), xytext=(-7 if left else 7, 4 if r["z"] > 0 else -11), textcoords="offset points",
                    ha="right" if left else "left", fontsize=8, color=INK)
ax.text(6.5, 1.02, "fibre and local links", transform=ax.get_xaxis_transform(), ha="center", va="bottom", color=INK2, fontsize=8.5)
ax.text(25.5, 1.02, "satellite links", transform=ax.get_xaxis_transform(), ha="center", va="bottom", color=INK2, fontsize=8.5)
ax.text(38.4, lim + 0.12, "99% limit for 31 ratios", ha="right", va="bottom", color=INK2, fontsize=8)
ax.set_xlim(0.2, 38.8)
ax.set_xticks([1, 5, 10, 15, 20, 25, 30, 35, 38])
ax.set_xlabel("ratio ID in Table 2 of the campaign paper", color=INK2)
ax.set_ylabel("z against the 2021 reference", color=INK2)
ax.grid(axis="y", color=GRID, lw=1)
ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="", color=BLUE, ms=7, label="primary ratio"),
           plt.Line2D([], [], marker="o", ls="", mfc="#ffffff", mec=MUTED, mew=1.8, ms=7, label="satellite ratio to INRIM, called unreliable by its authors"),
           plt.Line2D([], [], color=INK, lw=1.4, label="family-wise 99% limit")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=3, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.4, columnspacing=1.4)
fig.text(0.02, 0.95, "PROBE-0013 · 38 optical clock ratios of 2022 against the ratios recommended in 2021", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
