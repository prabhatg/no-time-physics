"""Exact scoring with outward-rounded Hamiltonian reference enclosures."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

REFS=("1","2","4","8")


def error_interval(prediction,enclosure):
    p=F(prediction)
    low,high=map(F,enclosure)
    return max(low-p,p-high,F(0)),max(abs(p-low),abs(p-high))


def max_interval(pairs):
    errors=[error_interval(*pair) for pair in pairs]
    return [max(values) for values in zip(*errors,strict=True)]


def score(forecast,vault):
    boundary,bulk=forecast["boundaries"],forecast["spectrum"]
    if boundary.keys()!=vault["boundaries"].keys() or bulk.keys()!=vault["spectrum"].keys():
        raise ValueError("Forecast and target identifiers differ")
    cases={}
    for key,trial in boundary.items():
        target=vault["boundaries"][key]
        certificates={}
        for r,data in trial.items():
            errors=max_interval((prediction[field],target["observations"][mark][port][field])
                                for mark,ports in data["data"].items() for port,prediction in ports.items()
                                for field in ("q","p"))
            far_interval=target["observations"]["1"]["remote"]["p"]
            certificates[r]={
                "error_bound":list(map(str,errors)),
                "cone":data["data"]["1"]["remote"]["p"]=="0",
                "all_exact_invariants":all(data["audit"].values())
                and data["steps"]==data["shadow_checks"]==data["angular_checks"],
                "static":data["static_equilibrium"] and data["static_compliance"]==target["static_compliance"],
                "physical_energy_differs":F(data["first_physical_energy_change"])!=0,
                "positive_shadow_metric":F(target["spectral_bound"])*F(1,2*int(r))**2 < 4,
                "flow_tail":F(far_interval[0])>0 or F(far_interval[1])<0,
                "midpoint_tail":F(target["midpoint_far_first"])!=0,
            }
        cases[key]={"steps":certificates,
                    "refines":32*F(certificates["8"]["error_bound"][1])<F(certificates["1"]["error_bound"][0]),
                    "far_flow_first":target["observations"]["1"]["remote"]["p"],
                    "far_midpoint_first":target["midpoint_far_first"]}

    modes={}
    for key,trial in bulk.items():
        target=vault["spectrum"][key]
        errors={r:error_interval(predicted,target["physical"]) for r,predicted in trial.items()}
        modes[key]={
            "refines":32*errors["8"][1]<errors["1"][0],
            "all_exact_discrepancies": all(low>0 for low,_ in errors.values()),
            "all_midpoint_discrepancies":all(F(value)!=F(target["midpoint"]) for value in trial.values()),
            "error_bounds":{r:list(map(str,pair)) for r,pair in errors.items()},
        }

    certificates=[r for case in cases.values() for r in case["steps"].values()]
    checks=("cone","all_exact_invariants","static","physical_energy_differs",
            "positive_shadow_metric","flow_tail","midpoint_tail")
    summary={
        "boundary_cases":len(cases),"bulk_modes":len(modes),
        "candidate_fixture_refinements":len(certificates),
        "boundary_refinements_better_than_32":sum(case["refines"] for case in cases.values()),
        "phase_refinements_better_than_32":sum(mode["refines"] for mode in modes.values()),
        "mode_residuals_vs_physical_and_midpoint":sum(mode["all_exact_discrepancies"]
                                                    and mode["all_midpoint_discrepancies"] for mode in modes.values()),
        "presentation_matches":forecast["presentation_matches"],
        **{check:sum(item[check] for item in certificates) for check in checks},
    }
    summary["requested_exact_target_achieved"]=(
        summary["physical_energy_differs"]==0 and summary["mode_residuals_vs_physical_and_midpoint"]==0
        and all(F(row["error_bound"][1])==0 for row in certificates))
    summary["registered_obstruction_test_pass"]=(
        len(cases)==summary["boundary_refinements_better_than_32"]==summary["presentation_matches"]==16
        and len(modes)==summary["phase_refinements_better_than_32"]
        ==summary["mode_residuals_vs_physical_and_midpoint"]==20
        and len(certificates)==64 and all(summary[k]==64 for k in checks))
    return {"summary":summary,"boundaries":cases,"spectrum":modes}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("predictions",type=Path)
    p.add_argument("vault",type=Path)
    p.add_argument("score",type=Path)
    args=p.parse_args()
    report=score(json.loads(args.predictions.read_text()),json.loads(args.vault.read_text()))
    with args.score.open("x") as out:
        json.dump(report,out,sort_keys=True,indent=2)
        out.write("\n")
    print(json.dumps(report["summary"],sort_keys=True,indent=2))
