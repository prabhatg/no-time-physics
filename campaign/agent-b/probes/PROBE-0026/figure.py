"""Agent B · PROBE-0026 · figure.svg from the score.  Written after the single score; it draws score.json and nothing else.

Usage: python3 figure.py [out.svg [score.json]]     (run from this directory)

Left: every non-radar reading with its uncertainty as scored, against the solar parallax predicted from one radar
calibration (vertical line).  Filled orange: beyond the limit.  Hollow blue: within.  Grey ticks: printed without an
uncertainty, not scored.  Right: the other radar apparatus, as light-time minus the calibration.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0026"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, ORANGE, MUTED = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230", "#8c8c8c"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
H = s["held_out"]; NR = {n["id"]: n for n in s["not_read"]}
NAMES = {"T-GILL-1889": "Gill 1889, three minor planets", "T-EROS-1900-HINKS-PHOT": "Hinks 1910, Eros photographs", "T-EROS-1900-HINKS-MICR": "Hinks 1910, Eros micrometer",
         "T-EROS-1900-PERRINE": "Perrine 1910, Eros photographs", "T-MARS-1924": "Spencer Jones & Halm 1924, Mars", "T-EROS-1931": "Spencer Jones 1941, Eros",
         "D-RABE-1950": "Rabe 1950, orbit of Eros", "D-LUNAR-INEQUALITY-1911": "Moon's parallactic inequality, 1911",
         "V-ABERRATION-1911": "aberration and speed of light, 1911", "V-RADIAL-1928": "Spencer Jones 1928, stellar velocities", "S-PIONEER-V-1960": "Pioneer V tracking, 1960",
         "R-GOLDSTONE-1961": "Goldstone 1961", "R-JODRELL-1961": "Jodrell Bank 1961", "R-USSR-1961": "USSR 1961", "R-RCA-1961": "RCA 1961"}
GROUPS = [("Triangulation (primary)", ["T-GILL-1889", "T-EROS-1900-HINKS-PHOT", "T-EROS-1900-PERRINE", "T-EROS-1900-HINKS-MICR", "T-MARS-1924", "T-EROS-1931"]),
          ("Gravitational (primary)", ["D-RABE-1950", "D-LUNAR-INEQUALITY-1911"]),
          ("Velocity-based and probe (apart)", ["V-RADIAL-1928", "V-ABERRATION-1911", "S-PIONEER-V-1960"])]
pi0 = s["prediction"]["parallax_arcsec"]
fig = plt.figure(figsize=(11.2, 5.6)); fig.patch.set_facecolor("#ffffff")
ax = fig.add_axes([0.245, 0.13, 0.36, 0.66]); bx = fig.add_axes([0.825, 0.50, 0.115, 0.29])
y, ticks, labels = 0.0, [], []
for title, ids in GROUPS:
    ax.text(8.7705, y, title, fontsize=8.5, color=INK, weight="bold", va="center", ha="left", clip_on=False)
    y -= 0.9
    for i in ids:
        if i in H:
            r = H[i]; col = ORANGE if r["beyond"] else BLUE
            ax.plot([r["value"] - r["sigma"], r["value"] + r["sigma"]], [y, y], color=col, lw=2.0, solid_capstyle="butt", zorder=3)
            ax.plot([r["value"]], [y], "o", ms=7.5, mfc=col if r["beyond"] else "#ffffff", mec=col, mew=1.6, zorder=5)
            ax.text(8.8178, y, "z = %+.2f" % r["z"], va="center", ha="left", fontsize=8, color=INK, weight="bold" if r["beyond"] else "normal", clip_on=False)
        else:
            v = NR[i]["value_printed_without_uncertainty"]
            if v:
                if 8.786 < float(v) < 8.817:
                    ax.plot([float(v)], [y], "|", ms=11, mec=MUTED, mew=1.8, zorder=4)
                else:
                    ax.annotate("", xy=(8.7863, y), xytext=(8.7885, y), arrowprops={"arrowstyle": "->", "color": MUTED, "lw": 1.4})
                ax.text(8.8178, y, "%s, no uncertainty" % v, va="center", ha="left", fontsize=7.5, color=INK2, clip_on=False)
            else:
                ax.text(8.8178, y, "not found", va="center", ha="left", fontsize=7.5, color=INK2, clip_on=False)
        ticks.append(y); labels.append(NAMES[i]); y -= 1.0
    y -= 0.45
ax.axvline(pi0, color=INK, lw=1.6, zorder=2)
ax.text(pi0, 1.05, "radar prediction\n%.5f″" % pi0, ha="center", va="bottom", fontsize=8, color=INK)
ax.set_xlim(8.786, 8.817); ax.set_ylim(y + 0.9, 0.7)
ax.set_yticks(ticks); ax.set_yticklabels(labels, color=INK)
ax.set_xlabel("solar parallax, seconds of arc (bars: one standard deviation as scored)", color=INK2)
ax.grid(axis="x", color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.plot([], [], "o", ms=7.5, mfc=ORANGE, mec=ORANGE, label="beyond the limit of %.3f" % s["limit"])
ax.plot([], [], "o", ms=7.5, mfc="#ffffff", mec=BLUE, mew=1.6, label="within")
ax.plot([], [], "|", ms=11, mec=MUTED, mew=1.8, ls="none", label="printed without an uncertainty")
ax.legend(loc="lower left", bbox_to_anchor=(-0.66, -0.19), ncol=3, frameon=False, fontsize=8, handletextpad=0.3, columnspacing=1.6)
tau0 = s["prediction"]["light_seconds"]; s0 = s["prediction"]["sigma_light_seconds"]
rids = ["R-GOLDSTONE-1961", "R-USSR-1961", "R-RCA-1961", "R-JODRELL-1961"]
bx.axvspan(-s0 * 1000, s0 * 1000, color="#eef4fc", zorder=0); bx.axvline(0, color=INK, lw=1.6, zorder=2)
for k, i in enumerate(rids):
    r = H[i]; d = (r["value"] - tau0) * 1000; e = r["sigma"] * 1000
    bx.plot([d - e, d + e], [k, k], color=BLUE, lw=2.0, solid_capstyle="butt", zorder=3)
    bx.plot([d], [k], "o", ms=7.5, mfc="#ffffff", mec=BLUE, mew=1.6, zorder=5)
    bx.text(20.5, k, "%+.2f" % r["z"], va="center", ha="left", fontsize=8, color=INK, clip_on=False)
bx.set_xlim(-19, 19); bx.set_ylim(len(rids) - 0.4, -0.6)
bx.set_yticks(range(len(rids))); bx.set_yticklabels([NAMES[i] for i in rids], color=INK)
bx.set_xlabel("light-time minus calibration,\nthousandths of a second", color=INK2)
bx.grid(axis="x", color=GRID, lw=1); bx.set_axisbelow(True); bx.tick_params(axis="y", length=0)
for sp in ("top", "right", "left"):
    bx.spines[sp].set_visible(False)
fig.text(0.765, 0.835, "Other radar apparatus (apart)", fontsize=8.5, color=INK, weight="bold", va="center")
fig.text(0.765, 0.33, "Calibration: Millstone 1961,\n%.4f ± %.4f light-seconds\n(shaded band).\n\nRadius input: International 1924.\nControl (1958 claim): z = %.0f, flagged." % (
    tau0, s0, s["control"]["z"]), fontsize=8, color=INK2, va="top")
fig.text(0.02, 0.955, "PROBE-0026 · %s" % s["verdict"].split(" (")[0], fontsize=11, color=INK, weight="bold", va="top")
fig.text(0.02, 0.905, "One radar echo delay predicts the solar parallax; the readings are what optical and dynamical instruments published before radar. "
         "Triangulation %d beyond, gravitational %d; %d of %d campaigns." % (s["primary_beyond_triangulation"], s["primary_beyond_gravitational"],
         len(s["campaigns_with_a_primary_reading_beyond"]), s["primary_campaigns_scored"]), fontsize=8, color=INK2, va="top")
fig.savefig(out, metadata={"Date": None})
