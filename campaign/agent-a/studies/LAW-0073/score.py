"""Score exact branch forecasts once the vault is opened."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

PORTS = ("center","left","right")


def history(case):
    return [case["observations"][mark] for mark in case["order"]]


def contrast(readout):
    return (F(readout[4])-F(readout[5]))/2


def score(forecasts, vault, audit):
    cases, targets = forecasts["cases"], vault["targets"]
    if cases.keys() != targets.keys():
        raise ValueError("Case IDs differ")
    results = {}
    for key, target in targets.items():
        c = cases[key]
        sequence = history(c)
        results[key] = {
            "exact": c["observations"] == target["observations"],
            "conserved": c["initial_budget"] == target["initial_budget"]
            and all(row["budget"] == c["initial_budget"] for row in sequence),
            "cuts": len(sequence),
        }
    pairs = []
    for a,b in vault["pairs"]:
        first,second = history(cases[a]),history(cases[b])
        d_a,d_b = targets[a]["descriptor"],targets[b]["descriptor"]
        difference = [
            contrast(l["ports"]["left"])-contrast(r["ports"]["left"])
            for l,r in zip(first,second,strict=True)
        ]
        pairs.append({
            "members":[a,b],
            "matched_static_stiffness":d_a["series_stiffness"]==d_b["series_stiffness"],
            "matched_total_inertia":d_a["total_inertia"]==d_b["total_inertia"],
            "matched_odd_linear_coefficient":d_a["leading_odd_inertia"]==d_b["leading_odd_inertia"],
            "split_odd_second_coefficient":d_a["second_odd_coefficient"]!=d_b["second_odd_coefficient"],
            "center_exact_match":all(l["ports"]["center"]==r["ports"]["center"]
                                     for l,r in zip(first,second,strict=True)),
            "quiet_optical_difference":any(difference[1:4]),
            "max_quiet_optical_difference":str(max(map(abs,difference[1:4]))),
            "descriptors":[d_a,d_b],
        })
    mirrors = sum(all(
        l["ports"][port][1:4] == r["ports"][port][1:4]
        and contrast(l["ports"][port]) == -contrast(r["ports"][port])
        for l,r in zip(history(cases[a]),history(cases[b]),strict=True) for port in PORTS
    ) for a,b in vault["mirrors"])
    zeros = sum(all(all(v=="0" for v in obs["ports"][p])
                    for obs in history(cases[key]) for p in PORTS) for key in vault["zeros"])
    grouped = ("matched_static_stiffness","matched_total_inertia","matched_odd_linear_coefficient",
               "split_odd_second_coefficient","center_exact_match","quiet_optical_difference")
    summary = {
        "cases":len(results),"exact_cases":sum(row["exact"] for row in results.values()),
        "conserved_cuts":sum(row["cuts"] for row in results.values() if row["conserved"]),
        "cuts":sum(row["cuts"] for row in results.values()),
        "clock_and_angle_comparisons":sum(row["cuts"]*len(PORTS)*4 for row in results.values()),
        "presentation_matches":forecasts["presentation_matches"],
        "matched_coarse_pairs_split":sum(all(row[key] for key in grouped) for row in pairs),
        "mixed_port_matches":sum(results[key]["exact"] for key in vault["mixed"]),
        "sign_mirrors":mirrors,"zero_controls":zeros,
        "canonical_locality_audit":audit["summary"],
    }
    summary["registered_pass"] = (
        summary["cases"] == summary["exact_cases"] == summary["presentation_matches"] == 72
        and summary["cuts"]==summary["conserved_cuts"]==864
        and summary["matched_coarse_pairs_split"]==len(pairs)==24
        and summary["mixed_port_matches"]==mirrors==zeros==8
        and audit["summary"]["registered_audit_pass"]
    )
    return {"summary":summary,"cases":results,"pairs":pairs}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for name in ("predictions","vault","audit","score"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    report = score(*(json.loads(path.read_text()) for path in (args.predictions,args.vault,args.audit)))
    with args.score.open("x") as out:
        json.dump(report,out,sort_keys=True,indent=2)
        out.write("\n")
    print(json.dumps(report["summary"],sort_keys=True,indent=2))
