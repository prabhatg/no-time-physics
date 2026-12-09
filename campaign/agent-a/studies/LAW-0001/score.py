"""Score observed issued counts only after a signed freeze. Does not call the apparatus."""
import argparse
import json
from pathlib import Path
import numpy as np
from predict import D, CASES, HERE, corrected_marginals, quadratic, selected_features


def score(issued, freeze):
    data = np.asarray([issued[n] for n in CASES])
    if data.shape != (len(CASES),3,3) or not np.issubdtype(data.dtype,np.integer):
        raise ValueError("expected integer 3x3 table for each registered case")
    if np.any(data<0) or np.any(data.sum(axis=(1,2)) != D["per_case_issues"]):
        raise ValueError("each case must include all issued trials, including misses")
    frequencies = data.reshape(1,len(CASES),9)/D["per_case_issues"]
    marg = corrected_marginals(frequencies)[0]
    result = {"issued":D["per_case_issues"],"response_corrected_dark_and_recoil":
              dict(zip(CASES,marg.tolist(),strict=True)), "models":{}}
    # A tensor product of centered bit weights undoes nominal flips, on the issued denominator.
    def bit_weights(miss, flip):
        return np.array([-flip, 1-flip, 0])/((1-miss)*(1-2*flip))
    wp = bit_weights(D["port_miss"],D["port_flip_given_return"])
    wr = bit_weights(D["recoil_miss"],D["recoil_flip_given_return"])
    result["joint_and_misses"] = {}
    for i, name in enumerate(CASES):
        f = data[i]/D["per_case_issues"]
        result["joint_and_misses"][name] = {
            "electrical_dark_and_one":float(f[1,1]),
            "response_corrected_dark_and_one":float(wp@f@wr),
            "port_missing":float(f[2,:].sum()), "recoil_missing":float(f[:,2].sum()),
            "both_missing":float(f[2,2]),
            "either_missing":float(f[2,:].sum()+f[:,2].sum()-f[2,2])}
    for model, prediction in freeze.items():
        regions = {}
        target = bool(max(prediction["corrected_standard_errors"][:6]) <= D["uncertainty_target"])
        for i, name in [(None,"all")] + list(enumerate(CASES)):
            region = prediction["regions"][name]
            center = np.asarray(region["mean"])
            cov = np.asarray(region["covariance"])
            statistic = float(quadratic(selected_features(frequencies,i),center,np.linalg.inv(cov))[0])
            regions[name] = {"statistic":statistic,"joint99_bound":region["threshold"],
                             "verdict": ("inconclusive" if not target else
                                         "outside" if statistic>region["threshold"] else "inside")}
        result["models"][model] = {"primary_precision_met":target, "regions":regions}
    return result


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--counts",type=Path,required=True)
    p.add_argument("--forecast", type=Path,default=HERE/"forecast.json")
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    result=score(json.loads(a.counts.read_text()),json.loads(a.forecast.read_text()))
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
