#!/usr/bin/env python3
"""PROBE-0037 · figure: largest relative error over the two clocks of Agent A's committed E1, E2 and volume-only calls on each
issued route, against the 1% tolerance; routes the consistency test flags are marked.  Usage: python3 figure.py <study dir> figure.svg"""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); s = json.load(open(root / "score.json")); flags = s["consistency_test"]["routes"]
order = [("primary-P1-plus", "Primary world 1, signs +"), ("primary-P1-minus", "Primary world 1, signs −"), ("primary-P2-plus", "Primary world 2, signs +"), ("primary-P2-minus", "Primary world 2, signs −"),
         ("volume-gain-plus", "Volume-channel gain alone, signs +"), ("volume-gain-minus", "Volume-channel gain alone, signs −"),
         ("gainlaw-X", "Gain law: scale change, world X"), ("gainlaw-Y", "Gain law: gains (1, r, r²), world Y (same counts)"),
         ("shared-X", "Shared clock response, world X"), ("shared-Y", "Shared clock response, world Y (same counts)"), ("inhomogeneous", "Inhomogeneous gates (transfer)")]
W, left, right, top, rh = 980, 360, 40, 96, 32; H = top + rh * len(order) + 80; x0, x1 = -4, math.log10(0.3)
X = lambda v: left + (math.log10(max(v, 1e-4)) - x0) / (x1 - x0) * (W - left - right)
ink, soft, grid, blue, green, gray, orange = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#1a7f37", "#8c959f", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Errors of Agent A\'s PROBE-0037 forecasts by route">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">Two channels with a shared gain recover the gate scale; a gain that follows the exponents does not</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Largest relative error over oscillator cycles and survival hazard. Circle: E1 (volume/worldline). Square: E2 (worldline/order). Triangle: volume only (T627). Simulation.</text>' % soft]
bottom = top + rh * len(order)
for e in range(-4, 0):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(10 ** e), top - 6, X(10 ** e), bottom, grid)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%g%%</text>' % (X(10 ** e), bottom + 18, soft, 100 * 10 ** e))
o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (X(0.01), top - 10, X(0.01), bottom, ink)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">tolerance 1%%</text>' % (X(0.01), top - 14, ink))
for n, (lab, name) in enumerate(order):
    y = top + rh * n + rh / 2; r = s["runs"][lab]; err = lambda rv: max(r[rv]["rel_error"].values())
    o.append('<text x="%d" y="%.1f" font-size="12" text-anchor="end" fill="%s">%s%s</text>' % (left - 12, y + 4, ink, name, "  [flagged]" if flags[lab]["flagged"] else ""))
    o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (X(err("E1")), y - 5, blue))
    o.append('<rect x="%.1f" y="%.1f" width="9" height="9" fill="%s"/>' % (X(err("E2")) - 4.5, y - 1, green))
    xv = X(err("volume_only")); o.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f Z" fill="%s"/>' % (xv, y + 1, xv - 5, y + 10, xv + 5, y + 10, gray))
o.append('<text x="20" y="%d" font-size="12" fill="%s">World Y rows have exactly the same counts as their world X rows, so no estimator can be right on both. [flagged]: the exact consistency test rejects the shared-gain law.</text>' % (H - 34, soft))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Markers left of the 1%% line pass on both clocks; the transfer row is scored separately.</text>' % (H - 14, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
