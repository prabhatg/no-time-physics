"""Agent B · PROBE-0025 · figure.svg from the score.  Written before any held unit was issued; tried on rehearsal scores.

Usage: python3 figure.py [out.svg [score.json [certification.json]]]     (run from this directory)

Left and middle: the reading cells of V and of VF on the primary arm.  Each cell shows wrong readings / decoded
readings at the decoder level, shaded by the wrong fraction.  A heavy outline marks a cell the instrument certified
from commissioning; a dashed outline marks a cell under the coverage gate.  Right: wrong calls per called unit for
V, VF and the rival R2, on the primary arm (blue) and the shifted arm (orange), with 99% bounds and the 0.5% limit.
"""
import json, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0025"})
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

INK, INK2, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
s = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
c = json.load(open(sys.argv[3] if len(sys.argv) > 3 else "commissioning/certification.json"))
W = s["decisive_test"]["wrong_call_limit"]


def shade(frac):
    """White at zero to mid grey at 5% or more: one neutral ramp, so ink text stays readable."""
    x = min(1.0, frac / 0.05) ** 0.5
    v = 1.0 - 0.34 * x
    return (v, v, v)


def cp(w, n, upper):
    import math
    if n == 0:
        return None
    lg = lambda k, p: math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log1p(-p)
    cdf = lambda k, p: sum(math.exp(lg(i, p)) for i in range(k + 1)) if k < n else 1.0
    if upper:
        lo, hi = w / n, 1.0
        if w >= n:
            return 1.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if cdf(w, mid) > 0.01 else (lo, mid)
        return hi
    if w == 0:
        return 0.0
    lo, hi = 0.0, w / n
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if 1.0 - cdf(w - 1, mid) < 0.01 else (lo, mid)
    return lo


fig = plt.figure(figsize=(11.6, 4.9))
fig.patch.set_facecolor("#ffffff")
axes = [fig.add_axes([0.065, 0.17, 0.27, 0.60]), fig.add_axes([0.385, 0.17, 0.27, 0.60]), fig.add_axes([0.745, 0.17, 0.235, 0.60])]
for ax, name in zip(axes[:2], ("V", "VF")):
    dec = s["decoder_level"][name]["primary"]; cells = c["instruments"][name]["cells"]
    for turn in range(4):
        for ref in range(4):
            key = "%d,%d" % (turn, ref)
            d = dec.get(key); cc = cells.get(key)
            if d is None and cc is None:
                ax.add_patch(Rectangle((ref, turn), 1, 1, fc="#ffffff", ec=GRID, lw=1))
                ax.text(ref + 0.5, turn + 0.5, "cannot\noccur" if 6 * turn + 6 * ref > 25 else "empty", ha="center", va="center", color="#9a9a9a", fontsize=7.5)
                continue
            n, w = (d["decoded"], d["wrong"]) if d else (0, 0)
            ax.add_patch(Rectangle((ref, turn), 1, 1, fc=shade(w / n if n else 0.0), ec=GRID, lw=1))
            ax.text(ref + 0.5, turn + 0.42, "%d" % w, ha="center", va="center", color=INK, fontsize=10.5, weight="bold" if w else "normal")
            ax.text(ref + 0.5, turn + 0.72, "of %s" % format(n, ","), ha="center", va="center", color=INK2, fontsize=7.5)
            if cc and cc["certified"]:
                ax.add_patch(Rectangle((ref + 0.05, turn + 0.05), 0.9, 0.9, fc="none", ec=INK, lw=2.0))
            elif cc and not cc["covered"]:
                ax.add_patch(Rectangle((ref + 0.05, turn + 0.05), 0.9, 0.9, fc="none", ec=INK2, lw=1.0, ls=(0, (3, 2))))
    ax.set_xlim(0, 4); ax.set_ylim(4, 0)
    ax.set_xticks([0.5, 1.5, 2.5, 3.5]); ax.set_xticklabels(["0–5", "6–11", "12–17", "18+"], color=INK)
    ax.set_yticks([0.5, 1.5, 2.5, 3.5]); ax.set_yticklabels(["0", "1", "2", "3–4"], color=INK)
    ax.set_xlabel("apparent refusals (spent fuel − reading)", color=INK2)
    if name == "V":
        ax.set_ylabel("whole turns of B in the reading", color=INK2)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    blk = s["instruments"][name]["primary"]
    ax.set_title("%s: wrong readings in each cell\ncalled %s of %s, wrong %d" % ("V, redundancy only" if name == "V" else "VF, with the refusal record",
                 format(blk["called"], ","), format(blk["issued"], ","), blk["wrong"]), fontsize=9.5, color=INK, loc="left")
ax = axes[2]
rows = [("V", "V"), ("VF", "VF"), ("R2", "R2, idlers\ncalibrated alone")]
top = W * 100 * 2.4
vals = []
for k, (name, lab) in enumerate(rows):
    for arm, col, dy in (("primary", BLUE, -0.17), ("shifted", ORANGE, 0.17)):
        b = s["instruments"][name][arm]
        if not b["called"]:
            ax.text(0.02, k + dy, "nothing called", va="center", ha="left", color=INK2, fontsize=7.5)
            continue
        f = 100.0 * b["wrong"] / b["called"]; lo = 100.0 * cp(b["wrong"], b["called"], False); hi = 100.0 * cp(b["wrong"], b["called"], True)
        vals.append((k + dy, f, lo, hi, col, b))
        top = max(top, hi * 1.25)
top = min(top, 12.0)
for y, f, lo, hi, col, b in vals:
    ax.plot([lo, min(hi, top)], [y, y], color=col, lw=1.6, solid_capstyle="butt", zorder=3)
    ax.plot([min(f, top)], [y], "o", ms=7, mfc=col, mec="#ffffff", mew=1.5, zorder=5)
    ax.text(max(min(hi, top), W * 100) + 0.03 * top, y, "%d / %s" % (b["wrong"], format(b["called"], ",")), va="center", ha="left", color=INK, fontsize=7.5)
ax.axvline(W * 100, color=INK, lw=1.2, ls=(0, (4, 3)), zorder=1)
ax.text(W * 100 + 0.02 * top, 2.52, "limit 0.5%", ha="left", va="center", color=INK, fontsize=8)
ax.set_xlim(0, top * 1.42); ax.set_ylim(2.6, -0.6)
ax.set_yticks(range(3)); ax.set_yticklabels([r[1] for r in rows], color=INK)
ax.set_xlabel("wrong calls per called unit, % (99% bounds)", color=INK2)
ax.grid(axis="x", color=GRID, lw=1); ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.plot([], [], "o", ms=7, mfc=BLUE, mec="#ffffff", label="primary arm")
ax.plot([], [], "o", ms=7, mfc=ORANGE, mec="#ffffff", label="shifted arm")
ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 1.0), ncol=2, frameon=False, fontsize=8, handletextpad=0.2, columnspacing=1.2, borderaxespad=0.2)
ax.set_title("Risk of what was called", fontsize=9.5, color=INK, loc="left", pad=24)
klass = s["class_call"]["called"] + ("" if s["class_call"]["locked_called"] is None else (", locked" if s["class_call"]["locked_called"] else ", not locked"))
fig.text(0.065, 0.955, "PROBE-0025 · sealed coupling law: %s · decisive test %s · class call %s (%s)" % (
    s["sealed_law"], s["study_result"], klass, "right" if s["class_call"]["right"] else "wrong"), fontsize=11, color=INK, weight="bold", va="top")
fig.text(0.065, 0.905, "Heavy outline: cell certified from commissioning. Dashed outline: under the coverage gate (withdrawn as out of range). "
         "Shade: wrong fraction, white at 0 to grey at 5% or more.", fontsize=8, color=INK2, va="top")
fig.text(0.065, 0.035, "R1, the public record alone, is wrong on %.1f%% of primary units. Counts are units; one sealed world." % (
    100.0 * s["rival_R1_public_record"]["primary"]["wrong_fraction"]), fontsize=8, color=INK2)
fig.savefig(out, metadata={"Date": None})
