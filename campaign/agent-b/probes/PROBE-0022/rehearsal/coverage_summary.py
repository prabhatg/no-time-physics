"""Agent B · PROBE-0022 · summary of the pre-freeze coverage study.

Usage: python3 coverage_summary.py WORLDS_DIR OUT.json

WORLDS_DIR holds one folder per world (law-scale-index), each made by the full chain on a throwaway seed:
make_hidden_group.py --seed N --law LAW [--scale X]; acquire_pair.py commission; acquire_pair.py held;
derive_hold.py; predict_hold.py; score_group.py.  The seed of world (law, scale, k) is
22000000 + (crc32("law-scale") mod 900000) * 10 + k.  This script only reads each world's score and hidden law.
"""
import json, pathlib, sys

root, rows = pathlib.Path(sys.argv[1]), []
for d in sorted(p for p in root.iterdir() if (p / "score.json").exists()):
    s, h = json.load(open(d / "score.json")), json.load(open(d / "hidden.json"))["truth"]["hold"]
    g = s["graded_against_hidden_law"]
    rows.append({"world": d.name, "law": h["law"], "scale": h["scale"], "seed": json.load(open(d / "hidden.json"))["seed"], "call": s["call"],
                 "class_call": g["class_call"], "forecast_check": g["forecast_check"], "study": g["study"],
                 "K_order": s["contrasts"]["order"]["chi2"], "K_size": s["contrasts"]["size"]["chi2"], "K_count": s["contrasts"]["count"]["chi2"],
                 "G4_control": s["contrasts"]["control"]["chi2"], "G2_totals": s["ramsey_totals"]["chi2"], "gates": s["gates"],
                 "candidate_registered": s["forecasts"]["B:candidate"]["registered"]["chi2"], "candidate_quadrature": s["forecasts"]["B:candidate"]["quadrature"]["chi2"],
                 "candidate_inside": s["decision"]["candidate_inside_both_regions"], "contrasts_the_law_moved": g.get("contrasts_the_law_moved")})
summary = {}
for r in rows:
    key = "%s, scale %g" % (r["law"], r["scale"])
    c = summary.setdefault(key, {"worlds": 0, "calls": {}, "class_right": 0, "class_wrong": 0, "no_call": 0, "forecast_check_right": 0, "study_pass": 0,
                                 "K_order_range": [1e99, 0], "K_size_range": [1e99, 0], "K_count_range": [1e99, 0]})
    c["worlds"] += 1
    c["calls"][r["call"]] = c["calls"].get(r["call"], 0) + 1
    c["class_right"] += r["class_call"] == "right"
    c["class_wrong"] += r["class_call"] == "wrong"
    c["no_call"] += r["call"] == "INCONCLUSIVE"
    c["forecast_check_right"] += r["forecast_check"] == "right"
    c["study_pass"] += r["study"] == "PASS"
    for k in ("K_order", "K_size", "K_count"):
        c[k + "_range"] = [min(c[k + "_range"][0], r[k]), max(c[k + "_range"][1], r[k])]
null = [r for r in rows if r["law"] in ("additive", "winding", "memory3")]
out = {"lane": "PROBE-0022", "agent": "B", "kind": "pre-freeze coverage study on throwaway seeds; no sealed configuration involved", "worlds": len(rows),
       "summary": summary,
       "null_statistics_over_additive_winding_memory3": {"worlds": len(null), "mean_K_order": sum(r["K_order"] for r in null) / max(1, len(null)),
                                                         "mean_K_size": sum(r["K_size"] for r in null) / max(1, len(null)), "mean_K_count": sum(r["K_count"] for r in null) / max(1, len(null)),
                                                         "mean_G4_control": sum(r["G4_control"] for r in rows) / max(1, len(rows)), "mean_G2_totals": sum(r["G2_totals"] for r in rows) / max(1, len(rows)),
                                                         "expected_mean": {"K_order": 6, "K_size": 4, "K_count": 4, "G4_control": 4, "G2_totals": 9}},
       "rows": rows}
json.dump(out, open(sys.argv[2], "w"), indent=1)
open(sys.argv[2], "a").write("\n")
for k, c in summary.items():
    print("%-22s worlds %d  calls %s  class right %d wrong %d no-call %d  forecast right %d" % (k, c["worlds"], c["calls"], c["class_right"], c["class_wrong"], c["no_call"], c["forecast_check_right"]))
