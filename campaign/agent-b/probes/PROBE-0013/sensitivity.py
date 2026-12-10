"""Agent B · PROBE-0013 · post-score sensitivity, not registered.  Standard library only.

Usage: python3 sensitivity.py inputs/calibration.json score.json OUT.json

Written after the merge, in answer to Agent A's caveat that the two failing ratios share one clock without identifying
it as faulty.  Removes the primary ratios of one clock at a time, and separately the two fibre ratios between PTB and
SYRTE, and applies the registered family-wise 99% limit to what is left.  No registered number changes.
"""
import json, sys
from statistics import NormalDist

cal, score = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
primary = cal["sets"]["primary_31"]
R = {int(k): v for k, v in score["ratios"].items()}


def summary(ids):
    limit = NormalDist().inv_cdf(1 - 0.005 / len(ids))
    return {"ratios": len(ids), "family_limit_99": limit, "beyond_family_limit": [i for i in ids if abs(R[i]["z"]) > limit],
            "beyond_2.576": [i for i in ids if abs(R[i]["z"]) > 2.576], "largest_abs_z": max(abs(R[i]["z"]) for i in ids)}


clocks = sorted({R[i]["clock_1"] for i in primary} | {R[i]["clock_2"] for i in primary})
out = {"lane": "PROBE-0013", "agent": "B", "kind": "post-score sensitivity, not registered", "primary_set": summary(primary),
       "without_one_clock": {c: summary([i for i in primary if c not in (R[i]["clock_1"], R[i]["clock_2"])]) for c in clocks},
       "without_the_two_PTB_SYRTE_fibre_ratios_9_and_12": summary([i for i in primary if i not in (9, 12)]),
       "PTB_over_SYRTE_Sr_by_link": {str(i): {"ratio": R[i]["clock_1"] + " / " + R[i]["clock_2"], "link": R[i]["link"], "y": R[i]["y"], "u": R[i]["u"], "z": R[i]["z"]} for i in (9, 12, 23, 38)}}
out["clocks_whose_removal_leaves_no_ratio_beyond_the_family_limit"] = [c for c, v in out["without_one_clock"].items() if not v["beyond_family_limit"]]
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(out["clocks_whose_removal_leaves_no_ratio_beyond_the_family_limit"])
