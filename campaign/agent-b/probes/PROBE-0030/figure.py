#!/usr/bin/env python3
"""PROBE-0030 · figure: every admitted variant of every scoreable primary study, as f in percent with its formal uncertainty.
Usage: python3 figure.py score.json figure.svg     Deterministic; standard library only."""
import json, sys
s = json.load(open(sys.argv[1])); L = s["limit"]
names = {"S1": "Dziembowski et al. 1999", "S2": "Bonanno et al. 2002", "S3": "Houdek and Gough 2011", "S4": "Bonanno and Fröhlich 2015", "S5": "Guenther and Demarque 1997", "S8": "Doğan et al. 2011"}
rows = [(k, v) for k, v in s["studies"].items() if v["role"] == "primary" and v["scoreable"]]; rows.sort(key=lambda kv: list(names).index(kv[0]))
W, left, right, top, rh = 880, 250, 150, 84, 46; H = top + rh * len(rows) + 62
x = lambda f: left + (100 * f + 8.0) / 16.0 * (W - left - right)
ink, soft, grid, mark, warn = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Seismic age of the Sun against the lead-lead age, every model variant of every study">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">The Sun\'s seismic age against the meteorites\' lead age, variant by variant</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">(seismic age + offset − lead age) / lead age, in percent. One mark per input-physics variant; bar: its formal uncertainty. Open: beyond the limit.</text>' % soft]
for p in (-8, -6, -4, -2, 0, 2, 4, 6, 8):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (x(p / 100), top - 8, x(p / 100), top + rh * len(rows), ink if p == 0 else grid, "1.2" if p == 0 else "1"))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%s%d%%</text>' % (x(p / 100), top + rh * len(rows) + 18, soft, "+" if p > 0 else "", p))
for i, (k, v) in enumerate(rows):
    y0 = top + rh * i; n = len(v["variants"])
    o.append('<text x="%d" y="%.1f" font-size="12.5" text-anchor="end" fill="%s">%s</text>' % (left - 14, y0 + rh / 2 + 4, ink, names[k]))
    for j, a in enumerate(v["variants"]):
        y = y0 + 8 + (rh - 16) * (j + 0.5) / n; out = abs(a["z"]) > L
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (x(a["f"] - a["sigma_f"]), y, x(a["f"] + a["sigma_f"]), y, warn if out else mark))
        o.append('<circle cx="%.1f" cy="%.1f" r="3.6" fill="%s" stroke="%s" stroke-width="1.6"/>' % (x(a["f"]), y, "#ffffff" if out else mark, warn if out else "#ffffff"))
    st = {"inside": "all inside", "model-unresolved": "variants disagree", "outside": "all outside"}[v["state"]]
    o.append('<text x="%d" y="%.1f" font-size="12" fill="%s">%s</text>' % (W - right + 12, y0 + rh / 2 + 4, warn if v["state"] != "inside" else soft, st))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Verdict of record: %s. The spread between model variants, not the data, sets the reach.</text>' % (H - 14, soft, s["verdict"].split(":")[0]))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
