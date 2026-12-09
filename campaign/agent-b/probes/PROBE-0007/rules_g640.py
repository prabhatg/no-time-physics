"""Agent B · PROBE-0002 · public forecast rules for the surveyed span of a two-layer stack.

Usage: python3 rules.py DESIGN.json INPUTS.json FORECASTS.json

Inputs per bench (one calibration campaign): calibrated 3 x 2 group-index matrix (rows red, blue, third; columns first and
second material) and three noisy half-transits per specimen.  No stage reading is read here.
Model supplied to every rule: static planar layers, u = N l with c = 1, no interface delay.

candidate_conditioned   joint errors-in-variables GLS over all specimens of a bench.  The calibration
                        error of the index matrix (one common-mode term per material, one independent
                        term per entry) is SHARED by every specimen measured with that calibration, so
                        the predictive covariance of the spans is full, not block diagonal.
rank3_timing_only       three-colour least squares; uncertainty from timing noise alone (the B217
                        row-space rule read literally on the calibrated matrix).
diag_index              per-specimen GLS that knows the size of the index uncertainty but treats it
                        as independent between colours, materials and specimens.
g597_two_colour         G597's frozen candidate on red and blue: invert unless |det| < 1e-5.
"""
import json
import sys
import numpy as np
from scipy.optimize import nnls

G = np.array([1.0, 1.0])


def prior_theta(design):
    c, i = design["calibration"]["common_mode_relative_sd"], design["calibration"]["independent_relative_sd"]
    return np.diag([c * c] * 2 + [i * i] * 6)


def sensitivity(index, thickness):
    """3 x 8 derivative of N l with respect to (eta_1, eta_2, zeta_11, zeta_12, ..., zeta_32)."""
    d = np.zeros((3, 8))
    for k in range(3):
        for j in range(2):
            d[k, j] = index[k, j] * thickness[j]
            d[k, 2 + 2 * k + j] = index[k, j] * thickness[j]
    return d


def candidate(index, readings, design):
    n = readings.shape[0]
    sig_u = design["timing"]["half_transit_sd"]
    a = np.kron(np.eye(n), index)                       # (3n, 2n)
    u = readings.reshape(-1)
    ell = np.array([nnls(index, r)[0] for r in readings])
    prior = prior_theta(design)
    for _ in range(design["linearisation_iterations"]):
        d = np.vstack([sensitivity(index, np.clip(l, 0.0, None)) for l in ell])    # (3n, 8)
        omega = sig_u ** 2 * np.eye(3 * n) + d @ prior @ d.T
        w = np.linalg.solve(omega, a)
        cov_l = np.linalg.pinv(a.T @ w, hermitian=True)
        ell = (cov_l @ (w.T @ u)).reshape(n, 2)
    pick = np.kron(np.eye(n), G[None, :])
    return pick @ ell.reshape(-1), pick @ cov_l @ pick.T


def rank3(index, readings, design):
    sig_u = design["timing"]["half_transit_sd"]
    inv = np.linalg.inv(index.T @ index)
    ell = readings @ index @ inv
    var = sig_u ** 2 * (G @ inv @ G)
    return ell @ G, np.eye(len(readings)) * var


def diag_index(index, readings, design):
    sig_u = design["timing"]["half_transit_sd"]
    rel2 = design["calibration"]["common_mode_relative_sd"] ** 2 + design["calibration"]["independent_relative_sd"] ** 2
    means, variances = [], []
    for r in readings:
        ell = nnls(index, r)[0]
        for _ in range(design["linearisation_iterations"]):
            omega = np.diag(sig_u ** 2 + rel2 * (index ** 2) @ (np.clip(ell, 0.0, None) ** 2))
            w = np.linalg.solve(omega, index)
            cov = np.linalg.pinv(index.T @ w, hermitian=True)
            ell = cov @ (w.T @ r)
        means.append(ell @ G)
        variances.append(G @ cov @ G)
    return np.array(means), np.diag(variances)


def g597(index, readings, design):
    two = index[:2]
    det = np.linalg.det(two)
    if abs(det) < design["thresholds"]["g597_determinant_floor"]:
        return None, det
    return readings[:, :2] @ np.linalg.inv(two).T @ G, det


def bracket(index, readings, slack):
    lo = np.max(readings / index.max(axis=1)[None, :], axis=1) * (1 - slack)
    hi = np.min(readings / index.min(axis=1)[None, :], axis=1) * (1 + slack)
    return lo, hi


def main(design_path, inputs_path, out_path):
    design, inputs = json.load(open(design_path)), json.load(open(inputs_path))
    rounding = design["stage"]["rounding_sd"] ** 2
    tau = design["thresholds"]["absolute_resolution_target"]
    out = {"lane": "PROBE-0002", "agent": "B", "kind": "frozen forecasts of stage readings; stage counts not read", "families": {}}
    for fam, benches in inputs["families"].items():
        out["families"][fam] = {}
        for bench, block in benches.items():
            index = np.array(block["calibrated_group_index"])
            labels = sorted(block["half_transits"])
            readings = np.array([block["half_transits"][lab] for lab in labels])
            entry = {"labels": labels, "rules": {}}
            for name, rule in (("candidate_conditioned", candidate), ("rank3_timing_only", rank3), ("diag_index", diag_index)):
                mean, cov = rule(index, readings, design)
                cov = cov + rounding * np.eye(len(labels))
                se = np.sqrt(np.diag(cov))
                entry["rules"][name] = {"span": mean.tolist(), "se": se.tolist(), "covariance": cov.tolist(),
                                        "absolute_span_resolved": bool(se.max() <= tau)}
            point, det = g597(index, readings, design)
            entry["rules"]["g597_two_colour"] = {"determinant": float(det), "identified": point is not None,
                                                 "span": None if point is None else point.tolist(),
                                                 "tolerance": design["thresholds"]["g597_tolerance"]}
            lo, hi = bracket(index, readings, design["thresholds"]["bracket_slack_relative"])
            entry["positivity_bracket"] = {"low": lo.tolist(), "high": hi.tolist()}
            ratio = index[:, 1] / index[:, 0]
            entry["calibrated_third_colour_departure"] = float(ratio[2] / ratio[:2].mean() - 1)
            out["families"][fam][bench] = entry
    json.dump(out, open(out_path, "w"), indent=1)
    for fam, benches in out["families"].items():
        se = [max(e["rules"]["candidate_conditioned"]["se"]) for e in benches.values()]
        print("%s: candidate max SE per bench %s; resolved benches %d of %d; g597 identified in %d" % (
            fam, " ".join("%.4f" % x for x in se), sum(e["rules"]["candidate_conditioned"]["absolute_span_resolved"] for e in benches.values()),
            len(benches), sum(e["rules"]["g597_two_colour"]["identified"] for e in benches.values())))


if __name__ == "__main__":
    main(*sys.argv[1:4])
