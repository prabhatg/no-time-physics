"""Score independently enclosed quantities and exact structural witnesses."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from numerics import dump
from covariance import compare_covariance


def comparison(a,b):
    a0,a1=map(F,a)
    b0,b1=map(F,b)
    return max(abs(a0-b1),abs(a1-b0)),max(a0-b1,b0-a1,F(0))


def score(predictions,vault,public):
    boundary,bulk=predictions["boundary"],predictions["spectrum"]
    if boundary.keys()!=vault["boundary"].keys() or bulk.keys()!=vault["spectrum"].keys():
        raise ValueError("Mismatched forecasts and vault keys")
    bt,st=map(F,(public["tolerance"]["boundary"],public["tolerance"]["half_trace"]))
    by_case={}
    for label,case in boundary.items():
        target=vault["boundary"][label]
        errors=[comparison(val,target[mark][sensor])
                for mark,values in case["observations"].items() for sensor,val in values.items()]
        maximum=max(pair[0] for pair in errors)
        sensor="right_p" if public["cases"][label]["impulse"]==0 else "left_p"
        by_case[label]={"upper_error":str(maximum),"within_tolerance":maximum<=bt,
                        "strict_first_far_zero":case["observations"]["1"][sensor]==["0","0"],
                        "exact_gates":case["all_gates_exact"],"hidden":case["hidden"]}
    by_mode={}
    for label,bands in bulk.items():
        maximum=max(comparison(a,b)[0] for a,b in zip(bands,vault["spectrum"][label],strict=True))
        by_mode[label]={"upper_error":str(maximum),"within_tolerance":maximum<=st}
    if predictions["ground"].keys()!=vault["ground"].keys():
        raise ValueError("Mismatch in covariance holdout")
    cov={}
    ct,at=map(F,(public["tolerance"]["cov_relative"],public["tolerance"]["cov_full"]))
    for label,candidate in predictions["ground"].items():
        system=public["cases"][label]
        comparison_result=compare_covariance(candidate,vault["ground"][label],system["masses"],system["springs"])
        cov[label]={**comparison_result,
                    "stationary":candidate["stationarity"],
                    "casimir":candidate["casimir"] and F(candidate["casimir_variance"])==F(public["pin"])/4,
                    "preparation_reach":candidate["preparation_reach"],
                    "covariance_pass":F(comparison_result["projected_upper"])<=ct
                    and F(comparison_result["full_upper"])<=at}
    witnesses=sum(row["hidden"]["readout_starts_zero"] and row["hidden"]["energy_exact"]
                  and row["hidden"]["initial_x_momentum"]=="0" and row["hidden"]["signed_witness"] is not None
                  for label,row in by_case.items() if label in vault["short"])
    summary={
        "boundary_cases":len(by_case),"boundary_passes":sum(row["within_tolerance"] for row in by_case.values()),
        "max_boundary_error":str(max(F(row["upper_error"]) for row in by_case.values())),
        "bulk_points":len(by_mode),"bulk_passes":sum(row["within_tolerance"] for row in by_mode.values()),
        "max_half_trace_error":str(max(F(row["upper_error"]) for row in by_mode.values())),
        "exact_energy_canonical_and_momentum_cases":sum(row["exact_gates"] for row in by_case.values()),
        "strict_long_controls":sum(by_case[label]["strict_first_far_zero"] for label in vault["long"]),
        "hidden_ambiguities":witnesses,
        "arbitrary_hidden_preparations_match":witnesses==0,
        "covariance_cases":len(cov),
        "covariance_passes":sum(c["covariance_pass"] for c in cov.values()),
        "stationary_preparation_passes":sum(c["stationary"] and c["casimir"] and c["preparation_reach"]<=6
                                            for c in cov.values()),
        "naive_covariance_rejections":sum(F(c["naive_lower"])>ct for c in cov.values()),
        "matched_remote_correlations":sum(F(c["reference_end_correlation_lower"])>0
                                           and F(c["prepared_end_correlation_lower"])>0 for c in cov.values()),
        "max_projected_covariance_error":str(max(F(c["projected_upper"]) for c in cov.values())),
        "max_full_covariance_error":str(max(F(c["full_upper"]) for c in cov.values())),
    }
    summary["registered_prepared_response_pass"]=(
        len(by_case)==summary["boundary_passes"]==summary["exact_energy_canonical_and_momentum_cases"]==14
        and len(by_mode)==summary["bulk_passes"]==24 and summary["strict_long_controls"]==2)
    summary["registered_preparation_pass"]=(
        summary["registered_prepared_response_pass"] and len(cov)==summary["covariance_passes"]
        ==summary["stationary_preparation_passes"]==12)
    return {"summary":summary,"boundary":by_case,"spectrum":by_mode,"covariance":cov}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("predictions","vault","public","score"):
        p.add_argument(name,type=Path)
    a=p.parse_args()
    result=score(*(json.loads(path.read_text()) for path in (a.predictions,a.vault,a.public)))
    dump(a.score,result)
    print(json.dumps(result["summary"],indent=2,sort_keys=True))
