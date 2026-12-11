#!/usr/bin/env python3
"""PROBE-0036 · figure: relative error of Agent A's tagged call on each issued route, both clocks, against the 1% tolerance.
Usage: python3 figure.py <study dir> figure.svg   Standard library only."""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); s = json.load(open(root / "score.json"))
order = [("primary-P1-plus", "Primary world 1, signs +"), ("primary-P1-minus", "Primary world 1, signs −"), ("primary-P2-plus", "Primary world 2, signs +"), ("primary-P2-minus", "Primary world 2, signs −"),
         ("pool-heterogeneous", "Pooling: heterogeneous"), ("pool-homogeneous", "Pooling: homogeneous"),
         ("drift-X", "Source drift, world X"), ("drift-Y", "Source drift, world Y (same counts)"), ("shape-X", "Shape, world X"), ("shape-Y", "Shape, world Y (same counts)"),
         ("shared-X", "Shared response, world X"), ("shared-Y", "Shared response, world Y (same counts)"), ("inhomogeneous", "Inhomogeneous transfer")]
W, left, right, top, rh = 940, 300, 40, 92, 30; H = top + rh * len(order) + 74; x0, x1 = -5, math.log10(0.3)
X = lambda v: left + (math.log10(max(v, 1e-5)) - x0) / (x1 - x0) * (W - left - right)
ink, soft, grid, blue, orange = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Errors of the LAW-0058 predictor on Agent B\'s independent holdout">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">One event record per gate predicts two unlike clocks on worlds it never saw, except where it cannot</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Relative error of Agent A\'s committed tagged call. Circle: oscillator cycles. Square: survival hazard. Simulation.</text>' % soft]
bottom = top + rh * len(order)
for e in range(-5, 0):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(10 ** e), top - 6, X(10 ** e), bottom, grid)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%g%%</text>' % (X(10 ** e), bottom + 18, soft, 100 * 10 ** e))
o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (X(0.01), top - 10, X(0.01), bottom, ink)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">tolerance 1%%</text>' % (X(0.01), top - 14, ink))
for n, (lab, name) in enumerate(order):
    y = top + rh * n + rh / 2; r = s["runs"][lab]["tagged"]; e = r["rel_error"]; c = blue if r["passed"] else orange
    o.append('<text x="%d" y="%.1f" font-size="12" text-anchor="end" fill="%s">%s</text>' % (left - 12, y + 4, ink, name))
    o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (X(e["cycles"]), y - 4, c)); o.append('<rect x="%.1f" y="%.1f" width="8" height="8" fill="%s"/>' % (X(e["hazard"]) - 4, y, c))
o.append('<text x="20" y="%d" font-size="12" fill="%s">The three "world Y" rows have exactly the same input as their "world X" rows, so no predictor can be right on both: the record is blind there.</text>' % (H - 30, soft))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Blue: within 1%% on that clock-run. Orange: outside.</text>' % (H - 12, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
