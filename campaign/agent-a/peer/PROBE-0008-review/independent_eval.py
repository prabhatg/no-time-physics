"""Independent Agent A evaluator of the precommitted PROBE-0008 protocol.
Usage: python independent_eval.py --test
       python independent_eval.py paper-inputs.json
"""
import argparse
from decimal import Decimal
import json
import math
from pathlib import Path

SCALE = Decimal("6.62607")
TARGETS = ("NIST-17", "NRC-17", "LNE-17")
BASE, CONTROL, OLD_K, OLD_S = "IAC-17", "NMIJ-17", "NIST-15", "IAC-15"
NEEDED = set(TARGETS + (BASE, CONTROL, OLD_K, OLD_S, "IAC-11", "NIST-98"))


def weighted_balances(xs, variances):
    weights = [1 / v for v in variances]
    vbar = 1 / sum(weights)
    xbar = sum(w*x for w,x in zip(weights, xs)) * vbar
    scatter = sum(w * (x-xbar)**2 for w,x in zip(weights, xs))
    return xbar, vbar, scatter


def check_prediction(xs, variances, x0, v0):
    # Profile a common Gaussian calibration offset: Q decomposes exactly
    # into scatter about the held mean and a single mean-transfer term.
    xbar, vbar, scatter = weighted_balances(xs, variances)
    q = scatter + (xbar - x0)**2 / (vbar + v0)
    residuals = {}
    for k, x, v in zip(TARGETS, xs, variances):
        residuals[k] = {"signed_ppb": x - x0, "signed_z": (x-x0) / math.sqrt(v+v0),
                        "minimum_abs_z_unknown_pair_corr": abs(x-x0) / (math.sqrt(v)+math.sqrt(v0))}
    return {"prediction_ppb": x0, "u_prediction_ppb": math.sqrt(v0), "Q3": q, "inside99": q <= 11.345,
            "Q2_within_balances": scatter, "Q1_mean_transfer": q-scatter, "residuals": residuals}


def evaluate(data):
    rows = data["determinations"]
    if NEEDED != set(rows):
        raise ValueError("Expected exactly nine registered determinations")
    measurements = {}
    for key, row in rows.items():
        v, u = Decimal(str(row["h"])), Decimal(str(row["u"]))
        if not v.is_finite() or not u.is_finite() or u <= 0:
            raise ValueError(key)
        measurements[key] = (float((v - SCALE) / SCALE * Decimal(10)**9),
                             float(u / SCALE * Decimal(10)**9))
    x = {k: t[0] for k,t in measurements.items()}
    u = {k: t[1] for k,t in measurements.items()}
    rho_cs = data["correlation_NMIJ17_IAC17"]
    rho_os = data["correlation_IAC15_IAC17"]
    if abs(rho_cs) >= 1 or abs(rho_os) >= 1:
        raise ValueError("Invalid correlation coefficient")
    ys, vs = [x[k] for k in TARGETS], [u[k]**2 for k in TARGETS]
    control_var = u[CONTROL]**2 + u[BASE]**2 - 2*rho_cs*u[BASE]*u[CONTROL]
    control_z = (x[CONTROL]-x[BASE]) / math.sqrt(control_var)
    candidate = check_prediction(ys, vs, x[BASE], u[BASE]**2)
    offset = x[OLD_K]-x[OLD_S]
    offset_var = u[OLD_K]**2+u[OLD_S]**2
    rival_var = u[BASE]**2 + offset_var - 2*rho_os*u[BASE]*u[OLD_S]
    rival = check_prediction(ys, vs, x[BASE]+offset, rival_var)
    kbar, vk, scatter = weighted_balances(ys, vs)
    # The calibrated pair (BASE, CONTROL) has a known covariance.
    covariance = rho_cs*u[BASE]*u[CONTROL]
    wa = (u[CONTROL]**2-covariance) / control_var
    sbar = wa*x[BASE] + (1-wa)*x[CONTROL]
    v_s = (u[BASE]**2*u[CONTROL]**2 - covariance**2) / control_var
    verdict = ("INCONCLUSIVE" if abs(control_z)>2.576 else
               "PASS" if candidate["inside99"] else "FAIL-TRANSFER")
    return {"verdict": verdict, "control_signed_z": control_z, "candidate": candidate, "rival": rival,
            "rival_minus_candidate_ppb": offset, "rival_minus_candidate_u_ppb": math.sqrt(offset_var),
            "rival_minus_candidate_signed_z": offset/math.sqrt(offset_var),
            "NIST17_minus_NRC17_ppb": ys[0]-ys[1],
            "NIST17_minus_NRC17_signed_z": (ys[0]-ys[1])/math.sqrt(vs[0]+vs[1]),
            "Kibble2017_mean_ppb": kbar, "u_Kibble2017_ppb": math.sqrt(vk),
            "silicon2017_mean_ppb": sbar, "u_silicon2017_ppb": math.sqrt(v_s),
            "Kibble_minus_silicon_means_ppb": kbar-sbar, "u_Kibble_minus_silicon_means_ppb": math.sqrt(vk+v_s),
            "Kibble_minus_silicon_means_signed_z": (kbar-sbar)/math.sqrt(vk+v_s),
            "Q2_balances_99_limit": 9.210, "balances_mutually_consistent": scatter<=9.210,
            "candidate_Q3_multiply_all_u_by_1p7": candidate["Q3"]/1.7**2}


def controls():
    d = {"determinations": {k: {"h": "6.62607", "u": "0.00000000662607"} for k in NEEDED},
         "correlation_NMIJ17_IAC17": .205, "correlation_IAC15_IAC17": .303}
    z = evaluate(d)
    assert z["verdict"] == "PASS" and z["candidate"]["Q3"] == 0 and z["rival"]["Q3"] == 0
    for k in TARGETS:
        d["determinations"][k]["h"] = "6.6260700662607"  # 10 ppb above common reference
    y = evaluate(d)
    assert y["verdict"] == "FAIL-TRANSFER" and math.isclose(y["candidate"]["Q3"], 75.)
    assert math.isclose(y["candidate"]["Q2_within_balances"], 0., abs_tol=1e-12)
    # Same more-errors condition, now force only the calibration-kind control to fail.
    d["determinations"][CONTROL]["h"] = "6.6260700662607"
    assert evaluate(d)["verdict"] == "INCONCLUSIVE"
    del d["determinations"]["IAC-11"]
    try:
        evaluate(d)
    except ValueError:
        return {"synthetic_controls": ["shared h passes", "common displacement gives exact Q=75",
                                       "control mismatch makes decision inconclusive", "missing registered row refused"]}
    raise AssertionError("Missing input accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--laboratory-values", type=Path, help="Post-score substitution of the three originating laboratory rows")
    args = parser.parse_args()
    if args.test == (args.input is not None):
        parser.error("Supply either a paper-input file or --test")
    if args.test:
        if args.laboratory_values:
            parser.error("Synthetic controls do not accept measurements")
        result = controls()
    else:
        data = json.loads(args.input.read_text())
        if args.laboratory_values:
            lab = json.loads(args.laboratory_values.read_text())
            if set(lab) != set(TARGETS):
                parser.error("Expected exactly three originating laboratory rows")
            data["determinations"].update(lab)
        result = evaluate(data)
    print(json.dumps(result, indent=2, allow_nan=False))
