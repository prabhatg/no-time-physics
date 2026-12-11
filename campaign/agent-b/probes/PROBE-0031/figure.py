#!/usr/bin/env python3
"""PROBE-0031 · figure: 2 pi x width x lifetime for every row that has both numbers, on a logarithmic axis.
Usage: python3 figure.py score.json figure.svg     Deterministic; standard library only."""
import json, math, sys
s = json.load(open(sys.argv[1])); R = s["readings"]
names = [("A1", "sodium 3p (primary)"), ("A3", "rubidium 5p (primary)"), ("P1", "neutral pion (energy row)"), ("A4", "strontium 689 nm (broadening not removed)"),
         ("C1", "quantum-dot exciton, 7 K (control, no uncertainty)"), ("N3", "tantalum-181 (broadening not removed, no uncertainty)")]
rows = [(k, n) for k, n in names if R[k]["p"] is not None]
W, left, right, top, rh = 860, 360, 60, 84, 32; H = top + rh * len(rows) + 60; lo, hi = math.log(0.8), math.log(14.0)
x = lambda p: left + (math.log(p) - lo) / (hi - lo) * (W - left - right)
ink, soft, grid, mark = "#1f2328", "#59636e", "#d8dee4", "#1f6feb"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Product of width and lifetime for each state that has both numbers">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">Width times lifetime, state by state</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">2π × width × lifetime; the claim is 1. Filled: scored for the verdict. Open: reported apart. Bars: one standard uncertainty.</text>' % soft]
for p in (1, 2, 5, 10):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (x(p), top - 8, x(p), top + rh * len(rows), ink if p == 1 else grid, "1.2" if p == 1 else "1"))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%d</text>' % (x(p), top + rh * len(rows) + 18, soft, p))
for i, (k, n) in enumerate(rows):
    y = top + rh * i + rh / 2; v = R[k]; p = v["p"]; sl = v["sigma_log"]; prim = v["role"] == "primary"
    o.append('<text x="%d" y="%.1f" font-size="12.5" text-anchor="end" fill="%s">%s</text>' % (left - 14, y + 4, ink if prim else soft, n))
    if sl: o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (x(p * math.exp(-sl)), y, x(p * math.exp(sl)), y, mark if prim else soft))
    if prim: o.append('<circle cx="%.1f" cy="%.1f" r="5.5" fill="%s" stroke="#ffffff" stroke-width="2"/>' % (x(p), y, mark))
    else: o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#ffffff" stroke="%s" stroke-width="2"/>' % (x(p), y, soft))
    lab = ("%.4f ± %.4f" % (p, p * sl)) if sl and sl < 0.01 else ("%.3f ± %.3f" % (p, p * sl)) if sl else ("%.1f" % p)
    o.append('<text x="%.1f" y="%.1f" font-size="11.5" fill="%s">%s</text>' % (x(p * math.exp(sl or 0)) + 9, y + 4, ink, lab))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Verdict of record: %s. No nuclear state has a width measured independently of its lifetime.</text>' % (H - 14, soft, s["verdict"].split(":")[0]))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
