#!/usr/bin/env python3
"""PROBE-0035 · figure: circular residual of every rival on every graded scored run, logarithmic.  Usage: python3 figure.py <study dir> figure.svg"""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); s = json.load(open(root / "score.json")); tol = json.load(open(root / "issue/scored-design.json"))["tolerance_rad"]
rows = [("C-fixed", "Charge × holonomy (k = −2 fixed)"), ("C", "Charge × holonomy (calibrated)"), ("L", "Lab-axis projection mimic"), ("E", "Energy gap × solid angle"),
        ("A", "Solid angle, same for all clocks"), ("W", "Charge × winding only"), ("R", "Charge × recorded crossings")]
W, left, right, top, rh = 940, 270, 40, 92, 40; H = top + rh * len(rows) + 70; x0, x1 = -6, math.log10(4)
X = lambda v: left + (math.log10(max(v, 1e-6)) - x0) / (x1 - x0) * (W - left - right)
ink, soft, grid, ok, bad = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Residuals of six rival rules on the scored free-loop runs">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">A free loop advances each clock by its charge times the solid angle</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Each mark is one graded run of the sealed set (24 of 26). Distance between the read phase and each rule&#8217;s prediction, in radians. Simulation.</text>' % soft]
bottom = top + rh * len(rows)
for e in range(-6, 1):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(10 ** e), top - 6, X(10 ** e), bottom, grid)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">10<tspan dy="-5" font-size="9">%d</tspan></text>' % (X(10 ** e), bottom + 18, soft, e))
o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (X(tol), top - 10, X(tol), bottom, ink)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">tolerance %.2f rad</text>' % (X(tol), top - 14, ink, tol))
graded = [r for r in s["runs"] if r["graded"]]
for i, (k, lab) in enumerate(rows):
    y = top + rh * i + rh / 2; c = ok if k.startswith("C") else bad
    o.append('<text x="%d" y="%.1f" font-size="12.5" text-anchor="end" fill="%s">%s</text>' % (left - 12, y + 4, ink, lab))
    for n, r in enumerate(graded):
        v = r["residual"][k]; o.append('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s" fill-opacity="0.6" stroke="#ffffff" stroke-width="0.6"/>' % (X(v), y + ((n * 7) % 11 - 5) * 1.6, c))
o.append('<text x="%.1f" y="%d" font-size="12.5" text-anchor="middle" fill="%s">|read phase − predicted phase| (radians, logarithmic; residuals below 10⁻⁶ drawn at 10⁻⁶)</text>' % ((left + W - right) / 2, bottom + 40, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
