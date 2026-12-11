#!/usr/bin/env python3
"""PROBE-0034 · figure: 99% bound on a drift of the beta-to-alpha decay ratio against per-object Rb-Sr precision.
Usage: python3 figure.py <study dir> figure.svg      Standard library only.  Planning values, not measurements."""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); S = json.load(open(root / "settings.json")); P = json.load(open(root / "planning.json"))
z, su = S["z99"], S["per_object_u_pb_relative_sigma"]
def bound(T, sr):
    so = math.sqrt(sr ** 2 + su ** 2); x = [t / 2 for t in T]; xb = sum(x) / len(x); return z * so / math.sqrt(sum((xi - xb) ** 2 for xi in x))
W, H, L, R, Tp, B = 900, 470, 90, 250, 70, 70; x0, x1, y0, y1 = -4, -2, -4, -1.5
X = lambda v: L + (math.log10(v) - x0) / (x1 - x0) * (W - L - R); Y = lambda v: H - B - (math.log10(v) - y0) / (y1 - y0) * (H - Tp - B)
ink, soft, grid, c1, c2 = "#1f2328", "#59636e", "#d8dee4", "#1f6feb", "#b35900"
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Planned bound on a drift of the rubidium to uranium decay ratio">' % (W, H),
     '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
     '<text x="20" y="28" font-size="16" font-weight="bold" fill="%s">How small a drift of the beta-to-alpha decay ratio four rocks could bound</text>' % ink,
     '<text x="20" y="50" font-size="12.5" fill="%s">99%% bound on the drift per billion years of look-back, against the Rb-Sr precision per rock. Planning values, not measurements.</text>' % soft]
for e in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2):
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(e), Tp, X(e), H - B, grid)); o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%g%%</text>' % (X(e), H - B + 18, soft, e * 100))
for e in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2):
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (L, Y(e), W - R, Y(e), grid)); o.append('<text x="%d" y="%.1f" font-size="12" text-anchor="end" fill="%s">%g</text>' % (L - 8, Y(e) + 4, soft, e))
sets = [("with_a_young_volcanic_object", c1, "with a 30-Myr volcanic rock"), ("without_it", c2, "ages 0.3 to 2.5 Gyr only")]
for key, c, lab in sets:
    T = S["object_sets_Gyr"][key]; pts = [10 ** (x0 + i * (x1 - x0) / 60) for i in range(61)]
    o.append('<polyline fill="none" stroke="%s" stroke-width="2.2" points="%s"/>' % (c, " ".join("%.1f,%.1f" % (X(p), Y(bound(T, p))) for p in pts)))
    o.append('<text x="%d" y="%.1f" font-size="12.5" fill="%s">%s</text>' % (W - R + 8, Y(bound(T, 1e-2)) + (12 if key == "with_a_young_volcanic_object" else -2), c, lab))
    a = P["object_sets"][key]["cases"]["best_in_situ_high_Rb_mica"]["residence"]["100"]["apparent_kappa_per_Gyr"]
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-dasharray="5 4" stroke-width="1.4"/>' % (L, Y(a), W - R, Y(a), c))
    o.append('<text x="%d" y="%.1f" font-size="12" fill="%s">100-kyr zircon residence, %s</text>' % (W - R + 8, Y(a) + 4, c, "young rock in" if key == "with_a_young_volcanic_object" else "no young rock"))
for name, sr in S["per_object_rb_sr_relative_sigma_cases"].items():
    v = bound(S["object_sets_Gyr"]["with_a_young_volcanic_object"], sr)
    o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="#ffffff" stroke-width="1.5"/>' % (X(sr), Y(v), c1))
o.append('<text x="%.1f" y="%d" font-size="12.5" text-anchor="middle" fill="%s">Rb-Sr precision per rock (1 sigma, relative)</text>' % ((L + W - R) / 2, H - B + 40, soft))
o.append('<text x="22" y="%.1f" font-size="12.5" fill="%s" transform="rotate(-90 22 %.1f)" text-anchor="middle">99%% bound on drift, per Gyr</text>' % ((Tp + H - B) / 2, soft, (Tp + H - B) / 2))
o.append('<text x="20" y="%d" font-size="12" fill="%s">Dots: the three sourced precision cases. Dashed: the apparent drift a 100-kyr zircon residence alone would produce.</text>' % (H - 10, soft))
o.append("</svg>"); open(sys.argv[2], "w").write("\n".join(o) + "\n")
