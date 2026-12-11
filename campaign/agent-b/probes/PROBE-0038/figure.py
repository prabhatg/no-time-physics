#!/usr/bin/env python3
"""PROBE-0038 · figure: per route, the largest gate-ratio error of F and the largest clock error of F, E1, E2 and volume only.
Usage: python3 figure.py <study dir> figure.svg   Standard library only."""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); s = json.load(open(root / "score.json"))
order = [("primary-P1-plus", "Primary world 1, signs +"), ("primary-P1-minus", "Primary world 1, signs −"), ("primary-P2-plus", "Primary world 2, signs +"), ("primary-P2-minus", "Primary world 2, signs −"),
         ("gainlaw-X", "Gain law: scale change, world X"), ("gainlaw-Y", "Gain law: gains (1, r, r²), world Y (same counts)"),
         ("stress-1", "Stress: dead time and background, run 1"), ("stress-2", "Stress: dead time and background, run 2"),
         ("drift-wavelength", "Wavelength drift (seen by the reference)"), ("drift-pitch", "Pitch drift (seen by the reference)"),
         ("low-contrast", "Low contrast (F refuses)"), ("coscaled-X", "Co-scaled reference, world X"), ("coscaled-Y", "Co-scaled reference, world Y (same payload)"),
         ("shared-X", "Shared clock response, world X"), ("shared-Y", "Shared clock response, world Y (same payload)")]
W, left, right, top, rh = 1000, 380, 40, 100, 30; H = top + rh * len(order) + 84; x0, x1 = -4, math.log10(0.3)
X = lambda v: left + (math.log10(min(max(v, 1e-4), 0.29)) - x0) / (x1 - x0) * (W - left - right)
ink, soft, grid, blue, green, gray, purple = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#1a7f37", "#8c959f", "#8250df"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Errors of Agent A\'s PROBE-0038 forecasts by route">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">Fringe spacing against a same-grid reference fixes every gate scale the counts could not</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Diamond: F, largest gate-ratio error. Circle: F, clocks. Square: E1 and E2 (larger), clocks. Triangle: volume only, clocks. Simulation.</text>' % soft]
bottom = top + rh * len(order)
for e in range(-4, 0):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(10 ** e), top - 6, X(10 ** e), bottom, grid)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%g%%</text>' % (X(10 ** e), bottom + 18, soft, 100 * 10 ** e))
o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (X(0.01), top - 10, X(0.01), bottom, ink)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">tolerance 1%%</text>' % (X(0.01), top - 14, ink))
for n, (lab, name) in enumerate(order):
    y = top + rh * n + rh / 2; r = s["runs"][lab]; ce = lambda rv: max(r[rv]["rel_error"].values()) if "rel_error" in r[rv] else None
    o.append('<text x="%d" y="%.1f" font-size="12" text-anchor="end" fill="%s">%s</text>' % (left - 12, y + 4, ink, name))
    if "gate_rel_error" in r["F"]:
        xg = X(max(r["F"]["gate_rel_error"])); o.append('<path d="M %.1f %.1f l 5 5 l -5 5 l -5 -5 Z" fill="%s"/>' % (xg, y - 9, purple))
    if ce("F") is not None: o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (X(ce("F")), y - 4, blue))
    else: o.append('<text x="%.1f" y="%.1f" font-size="11" fill="%s">F refused</text>' % (X(1e-4), y + 4, blue))
    e12 = max(ce("E1"), ce("E2")); o.append('<rect x="%.1f" y="%.1f" width="8" height="8" fill="%s"/>' % (X(e12) - 4, y, green))
    xv = X(ce("volume_only")); o.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f Z" fill="%s"/>' % (xv, y + 1, xv - 5, y + 10, xv + 5, y + 10, gray))
o.append('<text x="20" y="%d" font-size="12" fill="%s">World Y rows of the two collision pairs carry exactly the same public data as world X; F still gets every gate ratio, but no reading recovers Y\'s clocks.</text>' % (H - 36, soft))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Errors above 29%% are drawn at the right edge.</text>' % (H - 16, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
