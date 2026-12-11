#!/usr/bin/env python3
"""PROBE-0029 · figure: the products that could be formed, as ratios to their floors, on a logarithmic axis.
Usage: python3 figure.py score-programmed-exact.json figure.svg     Deterministic; standard library only."""
import json, math, sys
s = json.load(open(sys.argv[1])); R = s["rows"]; F2 = 0.10132118364233778
items = [("Squeezed clock, as independent probes", R["A3"]["floors"]["B2"]["product"] / F2, R["A3"]["floors"]["B2"].get("z"), "below the probe floor"),
         ("Squeezed clock, as joint action", R["A3"]["floors"]["B3"]["product"] / F2, R["A3"]["floors"]["B3"].get("z"), "not below"),
         ("Two strontium ensembles, as probes", R["A2"]["floors"]["B2"]["product"] / F2, R["A2"]["floors"]["B2"].get("z"), "unscored (no uncertainty)")]
W, left, right, top, rh = 900, 290, 230, 84, 44; H = top + rh * len(items) + 64
x = lambda r: left + (math.log10(r) + 1) / 4.0 * (W - left - right)
ink, soft, grid, mark, warn = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Clock sharpness products as ratios to their floors">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">What a sharp count costs: the three products that could be formed</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Product over its floor, logarithmic. Left of 1 is below the floor. Filled: conclusive when programmed timings are exact. Open: unscored.</text>' % soft]
for e in (-1, 0, 1, 2, 3):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (x(10 ** e), top - 8, x(10 ** e), top + rh * len(items), ink if e == 0 else grid, "1.2" if e == 0 else "1"))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%s</text>' % (x(10 ** e), top + rh * len(items) + 18, soft, {-1: "0.1", 0: "1 (floor)", 1: "10", 2: "100", 3: "1000"}[e]))
for i, (name, r, z, note) in enumerate(items):
    y = top + rh * i + rh / 2; done = z is not None
    o.append('<text x="%d" y="%.1f" font-size="12.5" text-anchor="end" fill="%s">%s</text>' % (left - 14, y + 4, ink, name))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (x(1), y, x(r), y, mark if done else warn))
    o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="%s" stroke-width="2"/>' % (x(r), y, mark if done else "#ffffff", "#ffffff" if done else warn))
    o.append('<text x="%d" y="%.1f" font-size="12" fill="%s">%s%s</text>' % (W - right + 12, y + 4, soft if done else warn, "%.3g · " % r, note))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Verdict of record: UNRESOLVED-INCOMPLETE. Thirteen other candidates gave no product.</text>' % (H - 14, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
