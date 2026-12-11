#!/usr/bin/env python3
"""T615 (PROBE-0028) · correction after a peer objection: the ring readings under the frozen rule as written.
Usage: python3 tiers.py <study dir> <out json>      Frozen scorer; the archive and score.json are not touched."""
import copy, json, pathlib, sys
ROOT = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "calibration"))
import score as S
design = json.load(open(ROOT / "design.json")); base = [r for r in json.load(open(ROOT / "inputs" / "readings.json"))["readings"] if r.get("primary")]
def tier(d2, d3):
    rd = copy.deepcopy(base)
    for r in rd:
        if r["id"] == "D2":
            if d2 is None: r["A_obs"] = r["sigma_A"] = None
            elif d2 == "thesis": r["A_obs"], r["sigma_A"] = 1.4571 ** 2 * 0.541, 1.4571 ** 2 * 0.003
        if r["id"] == "D3":
            if d3 is None: r["A_obs"] = r["sigma_A"] = None
            elif d3 == "review": r["A_obs"], r["sigma_A"] = 1.45707 ** 2 * 0.5424, 1.45707 ** 2 * 0.0002
    s = S.score(design, rd); k = s.get("fits", {}).get("one_kappa") or {}
    return dict(verdict=s["verdict"], scoreable=s["primary_scoreable"], registered=s["primary_registered"], unscoreable=s["unscoreable"], kappa=k.get("kappa"), sigma=k.get("sigma"),
                interval_at_the_limit=k.get("supported_interval"), z={i: round(v["z"], 2) for i, v in s["readings"].items() if v.get("scoreable")})
out = {"1_frozen_rule_as_written_no_own_index_for_either_ring": tier(None, None),
       "2_plus_1972_ring_with_the_thesis_index_(sensitivity)": tier("thesis", None),
       "3_plus_1977_ring_with_the_review_index_(provisional_rule_of_cf7eb2b6)": tier("thesis", "review"),
       "4_as_published_(both_rings_by_ratio_to_the_papers_own_theory,_post-freeze)": tier("ratio", "ratio")}
json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True); open(sys.argv[2], "a").write("\n")
for k, v in out.items(): print("%-76s %-30s %d/%d kappa=%.5f +- %.5f" % (k, v["verdict"][:30], v["scoreable"], v["registered"], v["kappa"], v["sigma"]))
