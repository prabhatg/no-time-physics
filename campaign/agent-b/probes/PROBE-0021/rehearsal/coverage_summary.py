"""Agent B · PROBE-0021 · summary of the pre-freeze coverage study (throwaway seeds, unscored, no count).

Usage: python3 coverage_summary.py WORLD_DIR [WORLD_DIR ...] > coverage-study.json

Each WORLD_DIR holds hidden.json and score.json written by the chain for one world: even index signed,
odd index rectified, hidden seed 940000 + index, bootstrap 300 replicates instead of 1000.  The statistics in
score.json are kept; the call and its grading are recomputed here with the frozen decide() and grade() of
evaluator/score_pair.py, so a change of grading does not need the worlds to be run again.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evaluator"))
import score_pair as sp

DESIGN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "design.json")))

rows = []
for d in sys.argv[1:]:
    s, h = json.load(open(d + "/score.json")), json.load(open(d + "/hidden.json"))
    st, f = s["statistics"], s["forecasts"]["B:candidate"]
    typed = s.get("typing_reliable", s["gates"]["G1_pair_typing"])
    new = sp.decide({"opposite": s["opposite_pairs"], "same": s["same_pairs"], "statistics": st}, typed, f, DESIGN)
    g = sp.grade(new["call"], h["truth"]["hold"]["law"])
    rows.append({"seed": int(h["seed"]), "law": h["truth"]["hold"]["law"], "call": new["call"], "study": g["study"], "class_call": g["class_call"],
                 "gates_failed": [k for k, v in new["gates"].items() if not v],
                 "K1": round(st["K1_quadrature_differences_of_opposite_pairs"]["chi2"], 2), "G2": round(st["G2_ramsey_magnitudes"]["chi2"], 2),
                 "G4": round(st["G4_same_sign_controls_both_ports"]["chi2"], 2),
                 "registered_differences_reported": round(st["reported_registered_differences_of_opposite_pairs"]["chi2"], 2),
                 "candidate_registered": round(f["registered"]["chi2"], 2), "candidate_quadrature": round(f["quadrature"]["chi2"], 2),
                 "max_combined_se": round(max(f["registered"]["max_combined_se"], f["quadrature"]["max_combined_se"]), 5),
                 "one_hold_per_magnitude_illustration": (round(s["post_reveal_illustration"]["chi2"], 2), s["post_reveal_illustration"]["dof"], round(s["post_reveal_illustration"]["limit"], 2)) if "post_reveal_illustration" in s else None})
rows.sort(key=lambda r: r["seed"])
out = {"study": "PROBE-0021 coverage of the decision rule", "synthetic": True, "bootstrap_replicates": 300, "worlds": len(rows), "by_law": {}}
for law in ("signed", "rectified"):
    sub = [r for r in rows if r["law"] == law]
    calls = {}
    for r in sub:
        calls[r["call"]] = calls.get(r["call"], 0) + 1
    out["by_law"][law] = {"worlds": len(sub), "calls": calls, "study_pass": sum(r["study"] == "PASS" for r in sub), "study_fail_call": sum(r["study"] == "FAIL-CALL" for r in sub),
                          "class_call_right": sum(r["class_call"] == "right" for r in sub), "class_call_wrong": sum(r["class_call"] == "wrong" for r in sub),
                          "class_right_forecast_wrong": sum(r["study"] == "CLASS-RIGHT, FORECAST-WRONG" for r in sub), "no_call": sum(r["study"] == "NO-CALL" for r in sub),
                          "K1_min": min(r["K1"] for r in sub), "K1_median": sorted(r["K1"] for r in sub)[len(sub) // 2], "K1_max": max(r["K1"] for r in sub),
                          "K1_mean": round(sum(r["K1"] for r in sub) / len(sub), 2), "G2_mean": round(sum(r["G2"] for r in sub) / len(sub), 2), "G4_mean": round(sum(r["G4"] for r in sub) / len(sub), 2),
                          "candidate_quadrature_min": min(r["candidate_quadrature"] for r in sub), "candidate_quadrature_max": max(r["candidate_quadrature"] for r in sub),
                          "candidate_registered_outside": sum(r["candidate_registered"] > 53.48577183623535 for r in sub),
                          "max_combined_se": max(r["max_combined_se"] for r in sub)}
ill = [r["one_hold_per_magnitude_illustration"] for r in rows if r["one_hold_per_magnitude_illustration"]]
out["one_hold_per_magnitude_illustration"] = {"what": "rectified worlds: the candidate's quadrature statistic on the holds whose sign the law copies", "worlds": len(ill),
                                               "inside_its_99_limit": sum(c <= lim for c, _, lim in ill)}
out["rows"] = rows
json.dump(out, sys.stdout, indent=1)
print()
