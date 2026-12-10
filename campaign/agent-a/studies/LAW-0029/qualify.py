"""Evaluate the prospective LAW-0029 trap gate without reading B/C roots."""
import argparse
import itertools
import json
import math

import numpy as np

from forecast import root_factor

OFFSETS = (-20, -10, 0, 10, 20)
KEYS = set(itertools.product("ABC", OFFSETS))
ORDER = ["F_A_Hz", "F_C_Hz", "q_A", "q_C", "a_A", "a_C"]
SYSTEMATICS = {"transverse", "curvature", "rf_drift", "reference", "polarizability"}


def ratio(order, cal):
    qa, qc, aa, ac = cal
    return root_factor(ac, qc, order) / root_factor(aa, qa, order)


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("expected finite number")
    return value


def evidence(value):
    return isinstance(value, str) and bool(value.strip())


def assess(data):
    if set(data) != {"mode", "calibration", "covariance_order", "covariance",
                     "qualification_points", "bias_hz", "evidence"}:
        raise ValueError("unexpected or missing input fields")
    mode = data["mode"]
    if mode not in ("synthetic", "measured"):
        raise ValueError("mode must be synthetic or measured")
    if data["covariance_order"] != ORDER:
        raise ValueError("unexpected covariance order")
    cov = np.array(data["covariance"], dtype=float)
    if cov.shape != (6, 6) or not np.isfinite(cov).all() or not np.array_equal(cov, cov.T):
        raise ValueError("covariance must be a finite symmetric 6x6 matrix")
    variances = cov.diagonal()
    if min(variances) <= 0:
        raise ValueError("every covariance variance must be positive")
    corr = cov / np.sqrt(np.outer(variances, variances))
    if np.linalg.eigvalsh(corr)[0] < -1e-10:
        raise ValueError("covariance must be positive semidefinite")
    cal = data["calibration"]
    if set(cal) != {"F_A_Hz", "q_A", "q_C", "a_A", "a_C"}:
        raise ValueError("only A root and A/C a/q calibration are admitted")
    anchor = number(cal["F_A_Hz"])
    theta = np.array([number(cal[key]) for key in ORDER[2:]])
    if anchor <= 0 or not 0 < theta[0] < theta[1]:
        raise ValueError("expected a positive anchor and increasing positive q")
    bias = data["bias_hz"]
    if set(bias) != SYSTEMATICS or min(map(number, bias.values())) < 0:
        raise ValueError("expected all five nonnegative bias bounds")

    points = data["qualification_points"]
    keys = [(p["setting"], p["offset_khz"]) for p in points]
    complete = len(keys) == len(KEYS) and set(keys) == KEYS
    points_pass = complete and all(
        p["bounded_motion"] is True and p["three_modes_identified"] is True
        and evidence(p["record"]) for p in points
    )
    refs = data["evidence"]
    required = {"axis_survey", "rf_dc_calibration", "covariance_basis",
                "bias_basis", "escrow_receipt"}
    provenance = set(refs) == required and all(map(evidence, refs.values()))

    models = {}
    for name, order in (("full", 12), ("two_harmonic", 2)):
        r = ratio(order, theta)
        # Jacobian of F_C - F_A * R. F_C itself remains blinded.
        gradient = [-r, 1.0]
        for i in range(4):
            step = np.zeros(4)
            step[i] = 1e-6
            gradient.append(-anchor * (ratio(order, theta + step) -
                                       ratio(order, theta - step)) / (2 * step[i]))
        g = np.array(gradient)
        sigma = math.sqrt(max(0, float(g @ cov @ g)))
        margin = 2.576 * sigma + sum(bias.values())
        models[name] = {"contrast_hz": anchor * (r - 1), "sigma_hz": sigma,
                        "margin_hz": margin}
    separation = abs(models["full"]["contrast_hz"] - models["two_harmonic"]["contrast_hz"])
    gates = {
        "all_15_scan_points": points_pass,
        "evidence_references_present": provenance,
        "sigma_at_most_150_hz": all(m["sigma_hz"] <= 150 for m in models.values()),
        "bias_at_most_100_hz": sum(bias.values()) <= 100,
        "transverse_target_at_most_40_hz": bias["transverse"] <= 40,
        "intervals_disjoint": separation > sum(m["margin_hz"] for m in models.values()),
    }
    # The frozen protocol treats 40 Hz as an allocation target, not a hard gate.
    passed = all(v for k, v in gates.items() if not k.startswith("transverse_target"))
    status = ("REHEARSAL_PASS" if passed else "REHEARSAL_BLOCKED") if mode == "synthetic" else (
        "RECORDS_PASS_NUMERIC_GATE" if passed else "UNRESOLVED")
    return {"status": status, "gates": gates, "models": models,
            "separation_hz": separation, "bias_total_hz": sum(bias.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("qualification_json")
    args = parser.parse_args()
    with open(args.qualification_json) as handle:
        print(json.dumps(assess(json.load(handle)), indent=2))
