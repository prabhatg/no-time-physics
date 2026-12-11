#!/usr/bin/env python3
"""PROBE-0032 · figure: rock against laboratory, in percent.  Filled: the three primary identity rows that have a value.
Open: the uranium rows of the declared sensitivity.   Usage: python3 figure.py <study dir> figure.svg      Standard library only."""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); rd = json.load(open(root / "inputs/readings.json")); ex = json.load(open(root / "post-score/extras.json"))
items = []
names = {"Rb/Phalaborwa": "Rubidium · Phalaborwa", "Rb/Kovdor": "Rubidium · Kovdor", "K/Phalaborwa": "Potassium to calcium · Phalaborwa"}
for r in rd["rows"]:
    m = r["measurements"][0]
    if m["lnR"] is None: continue
    fs = [100 * (m["lnR"] - l["ln_rho"]) for l in rd["lab"][r["nuclide"]]]; s = 100 * max(math.sqrt(m["s"] ** 2 + l["s"] ** 2 + rd["s_ln_U"] ** 2) for l in rd["lab"][r["nuclide"]])
    items.append((names[r["id"]], min(fs), max(fs), s, True))
U = ex["S2_uranium"]; e = U["excess_of_L235_over_L238_against_the_counting_ratio_percent"]; sj = U["counting_ratio_standard_uncertainty_percent"]
items.append(("Uranium-235 against 238 · ten zircon samples", min(e.values()), max(e.values()), sj, False))
W, left, right, top, rh = 900, 310, 250, 84, 46; H = top + rh * len(items) + 64
x = lambda f: left + (f + 2.0) / 3.0 * (W - left - right)
ink, soft, grid, mark, warn = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Decay logarithms in rocks against laboratory half-life ratios, in percent">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">Decay counts in rocks against laboratory half-lives</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">Rock ratio over laboratory ratio, minus one, in percent. Thick: range over laboratory values or samples. Thin: one standard uncertainty.</text>' % soft]
for p in (-2, -1.5, -1, -0.5, 0, 0.5, 1):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (x(p), top - 8, x(p), top + rh * len(items), ink if p == 0 else grid, "1.2" if p == 0 else "1"))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%s%g%%</text>' % (x(p), top + rh * len(items) + 18, soft, "+" if p > 0 else "", p))
for i, (name, lo, hi, s, primary) in enumerate(items):
    y = top + rh * i + rh / 2; c = mark if primary else warn
    o.append('<text x="%d" y="%.1f" font-size="12.5" text-anchor="end" fill="%s">%s</text>' % (left - 14, y + 4, ink, name))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.5"/>' % (x(lo - s), y, x(hi + s), y, c))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (x(lo), y, x(hi), y, c))
    o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="%s" stroke-width="2"/>' % (x((lo + hi) / 2), y, c if primary else "#ffffff", "#ffffff" if primary else c))
    o.append('<text x="%d" y="%.1f" font-size="12" fill="%s">%s</text>' % (W - right + 12, y + 4, soft if primary else warn, ("%+.2f%% to %+.2f%%" % (lo, hi) if hi - lo > 0.005 else "%+.2f%%" % lo) + (" · primary" if primary else " · sensitivity only")))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Verdict of record: UNRESOLVED-INCOMPLETE. No rock-against-rock comparison was admissible, so transfer is not tested.</text>' % (H - 14, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
