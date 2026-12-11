#!/usr/bin/env python3
"""PROBE-0033 · figure: every scored prediction of the held-out issue, as |observed - predicted| in units of the
instrument's own standard uncertainty, on a logarithmic axis.   Usage: python3 figure.py <study dir> figure.svg     Standard library only."""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); ex = json.load(open(root / "post-score/extras.json")); sc = json.load(open(root / "score.json"))["totals"]
clean = ex["clean_predictions"]["abs_z"]; blind = ex["blind_failures"]["abs_z"]; lo, hi = ex["clean_predictions"]["limits_used"]
W, H, left, right, top, rh = 920, 330, 250, 40, 92, 82; x0, x1 = math.log10(0.003), math.log10(5000)
x = lambda v: left + (math.log10(max(v, 0.003)) - x0) / (x1 - x0) * (W - left - right)
ink, soft, grid, blue, orange = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Prediction errors in the held-out issue of PROBE-0033 in units of the stated uncertainty">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">Held-out counts predicted from probe clocks: where it works and where it fails silently</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Each mark is one prediction in the sealed issue (48 simulated worlds). Distance from the observed count, in units of the stated uncertainty.</text>' % soft]
bottom = top + 2 * rh
for p in (0.01, 0.1, 1, 10, 100, 1000):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1"/>' % (x(p), top - 6, x(p), bottom, grid))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%g</text>' % (x(p), bottom + 18, soft, p))
o.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" opacity="0.16"/>' % (x(lo), top - 6, x(hi) - x(lo), bottom - top + 6, ink))
o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.2"/>' % (x(lo), top - 6, x(lo), bottom, ink))
o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">stated limit, %.1f to %.1f</text>' % (x((lo * hi) ** 0.5), top - 12, ink, lo, hi))
rows = [("Nothing new for this clock", "%d predictions, %d inside the limit" % (sc["clean_predictions"], sc["clean_covered"]), clean, blue),
        ("Moved by something the probes", "could not see: %d predictions, none flagged, none right" % sc["blind_failures"], blind, orange)]
for i, (a, b, vals, c) in enumerate(rows):
    y = top + rh * i + rh / 2
    o.append('<text x="20" y="%.1f" font-size="12.5" font-weight="bold" fill="%s">%s</text>' % (y - 6, ink, a)); 
    for j, piece in enumerate(([b] if len(b) < 38 else [b[:b.index(":") + 1], b[b.index(":") + 2:]])): o.append('<text x="20" y="%.1f" font-size="12" fill="%s">%s</text>' % (y + 11 + 15 * j, soft, piece))
    for n, v in enumerate(vals):
        dy = ((n * 37) % 23 - 11) * 2.2
        o.append('<circle cx="%.1f" cy="%.1f" r="3" fill="%s" fill-opacity="0.55" stroke="#ffffff" stroke-width="0.6"/>' % (x(v), y + dy, c))
o.append('<text x="%.1f" y="%d" font-size="12.5" text-anchor="middle" fill="%s">distance between observed and predicted count, in stated standard uncertainties (logarithmic)</text>' % ((left + W - right) / 2, bottom + 40, soft))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Simulation, not a measurement. In a further %d states the probes did see something new and the instrument withheld its prediction.</text>' % (H - 12, soft, sc["must_flag"]))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
