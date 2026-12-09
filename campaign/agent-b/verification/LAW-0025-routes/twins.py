"""Agent B review for LAW-0026 (no count): routes that share every return from the third onward but not the second.
Usage: python3 -I twins.py ROUTES.json OUT.json"""
import json, sys
R = json.load(open(sys.argv[1]))
byret = {}
for r in R["routes"]:
    byret.setdefault((r["third"], r["fourth"], r["fifth"], r["sixth"], r["seventh"]), []).append(r)
out = []
for key, group in sorted(byret.items()):
    if len(group) == 2:
        a, b = sorted(group, key=lambda r: -r["multipliers"][1])
        out.append({"returns_third_to_seventh_in_periods": list(key), "long_second_flight": a["multipliers"], "short_second_flight": b["multipliers"],
                    "second_return_in_periods": [round(1 + a["multipliers"][1], 2), round(1 + b["multipliers"][1], 2)],
                    "fundamental_x": [a["x1"], b["x1"]], "second_harmonic_x": [a["x2"], b["x2"]], "fundamental_difference": b["x1"] - a["x1"]})
json.dump({"twin_pairs": out}, open(sys.argv[2], "w"), indent=1)
for t in out:
    print(t["returns_third_to_seventh_in_periods"], "x1 %+.6f vs %+.6f, difference %+.6f" % (*t["fundamental_x"], t["fundamental_difference"]))
