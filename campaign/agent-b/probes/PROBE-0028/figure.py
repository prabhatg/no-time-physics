#!/usr/bin/env python3
"""PROBE-0028 · figure: each scoreable reading's distance from the claim, in units of its own total uncertainty.
Usage: python3 figure.py score.json figure.svg     Deterministic; standard library only."""
import json, sys
s = json.load(open(sys.argv[1])); R = s["readings"]; L = s["limit"]
order = ["F1", "F2", "F3-1", "F3-2", "F3-3", "R2", "D2", "D3", "D2-own-index", "D3-provisional-rule"]
names = {"F1": "Fizeau 1851/59, water", "F2": "Michelson and Morley 1886, water", "F3-1": "Zeeman 1916, water, 450.0 nm", "F3-2": "Zeeman 1916, water, 458.0 nm",
         "F3-3": "Zeeman 1916, water, 546.1 nm", "R2": "Zeeman et al. 1920, flint-glass rods", "D2": "Bilger and Zavodny 1972, silica disc",
         "D3": "Bilger and Stowell 1977, silica disc", "D2-own-index": "1972 disc, thesis index (apart)", "D3-provisional-rule": "1977 disc, provisional rule (apart)"}
rows = [k for k in order if k in R and R[k].get("scoreable")]
W, left, right, top, rh = 860, 330, 40, 78, 30; H = top + rh * len(rows) + 64
x = lambda z: left + (z + 4.0) / 8.0 * (W - left - right)
ink, soft, grid, mark, warn = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Distance of each drag reading from the claim in units of its uncertainty">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">Light in moving water and glass: each reading against one invariant speed</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">(observed − claim) / total uncertainty. Claim: the composition rule uses the vacuum speed of light, with Lorentz\'s dispersion term.</text>' % soft]
for z in (-4, -3, -2, -1, 0, 1, 2, 3, 4):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (x(z), top - 8, x(z), top + rh * len(rows), ink if z == 0 else grid, "1.2" if z == 0 else "1"))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%+d</text>' % (x(z), top + rh * len(rows) + 18, soft, z) if z else '<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">0</text>' % (x(0), top + rh * len(rows) + 18, soft))
for z in (-L, L):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.5" stroke-dasharray="5 4"/>' % (x(z), top - 8, x(z), top + rh * len(rows), warn))
o.append('<text x="%.1f" y="%d" font-size="11.5" text-anchor="end" fill="%s">frozen limit %.3f</text>' % (x(L) - 5, top - 12, warn, L))
for i, k in enumerate(rows):
    y = top + rh * i + rh / 2; v = R[k]; z = v["z"]; prim = v["primary"]
    o.append('<text x="%d" y="%.1f" font-size="12.5" text-anchor="end" fill="%s">%s</text>' % (left - 14, y + 4, ink if prim else soft, names[k]))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (x(z - 1), y, x(z + 1), y, mark if prim else soft))
    if prim: o.append('<circle cx="%.1f" cy="%.1f" r="5.5" fill="%s" stroke="#ffffff" stroke-width="2"/>' % (x(z), y, mark))
    else: o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#ffffff" stroke="%s" stroke-width="2"/>' % (x(z), y, soft))
    o.append('<text x="%.1f" y="%.1f" font-size="11.5" fill="%s">%+.2f</text>' % (x(z + 1) + 6, y + 4, ink, z))
yb = top + rh * len(rows) + 40
o.append('<text x="20" y="%d" font-size="12" fill="%s">Filled: readings in the verdict (%d of %d registered could be scored). Hollow: the same two rings read by the rule not of record. Bars: one unit.</text>' % (yb, soft, s["primary_scoreable"], s["primary_registered"]))
o.append('<text x="20" y="%d" font-size="12" fill="%s">One fitted value for all: kappa = %.4f ± %.4f, set by the 1977 ring alone; without it %s.</text>' % (yb + 17, soft, s["fits"]["one_kappa"]["kappa"], s["fits"]["one_kappa"]["sigma"], "1.003 ± 0.005"))
o.append('</svg>')
open(sys.argv[2], "w").write("\n".join(o) + "\n")
