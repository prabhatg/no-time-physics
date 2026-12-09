"""Agent B · PROBE-0007 · public forecast rules for the stage length of ranged targets.

Usage: python3 forecast.py DESIGN.json INPUTS.json FORECASTS.json

Mechanics (mechanics_g644.py is an unchanged copy of the PROBE-0005 rules): the site's calibration launches give
a, beta = 1/c^2 and the stage zero offset d; c_mech = beta^-1/2.
Optics (rules_g640.py is an unchanged copy of the PROBE-0002 rules): half-transit times of the unit fiducial and
of each target at three colours, with the index columns (1, calibrated 1 + r_k), give the vacuum one-way light
time theta of each, with the index-calibration error shared.  A target is used when all three transits exist.
  candidate_one_speed        l = d + c_mech theta        light travels at the mechanical invariant speed
  supplied_c                 l = d + theta               c = 1 supplied
  no_refractive_correction   l = d + c_mech (red half-transit)
  optical_ruler_control      l = mean over colours of target half-transit / fiducial half-transit; no speed enters
Call per site from the unit fiducial alone: z = ln(c_mech theta_fiducial) / its standard error; "light slower"
above call_z, "light faster" below -call_z, otherwise "none"; resolved when that standard error is at most
resolved_relative_se.  No target stage count is read anywhere in this file.
"""
import json
import sys
import numpy as np

import mechanics_g644 as mech
import rules_g640 as g


def site_forecast(block, nu, vc, design):
    span = block["unit_fiducial_count"] - block["home_fiducial_count"]
    p, sgn = 1.0 / abs(span), np.sign(span)
    vs = design["stage"]["per_read_variance_counts2"]
    sx2, st2 = p * p * vs, vc / nu ** 2
    cal = {k: v for k, v in block["launches"].items() if v["counter"] is not None and v["stage_count"] is not None}
    tau = np.array([cal[k]["counter"] / nu for k in sorted(cal)])
    x = np.array([sgn * (cal[k]["stage_count"] - block["home_fiducial_count"]) * p for k in sorted(cal)])
    theta, cov, _ = mech.fit(tau, x, sx2, st2, design)
    a, beta, d = (float(t) for t in theta)
    c_mech = beta ** -0.5
    rel_c2 = cov[1, 1] / (4 * beta * beta)
    labels_all = sorted(block["targets"])
    labels = [k for k in labels_all if all(t is not None for t in block["targets"][k]["transit"])]
    sig_h = float(np.sqrt(vc) / nu / 2)
    hf = np.array(block["unit_fiducial_transit"]) / nu / 2
    h = np.array([block["targets"][k]["transit"] for k in labels]) / nu / 2
    index = np.column_stack([np.ones(3), np.array(block["calibrated_index"])])
    od = dict(design, timing={"half_transit_sd": sig_h})
    span_t, cov_t = g.candidate(index, np.vstack([hf, h]), od)
    th_f, th, ct = float(span_t[0]), span_t[1:], cov_t[1:, 1:]
    n = len(labels)
    one = np.ones(n)

    def with_mech(scale_theta, grad_beta):
        gm = np.column_stack([np.zeros(n), grad_beta, one])
        return gm @ cov @ gm.T

    out = {"target_labels": labels_all, "targets_without_three_transits": [k for k in labels_all if k not in labels], "calibration_used": len(cal),
           "calibration_dropped": len(block["launches"]) - len(cal), "stage_read_variance": sx2, "rules": {}}
    rules = {}
    rules["candidate_one_speed"] = (d + c_mech * th, with_mech(th, -th / (2 * beta ** 1.5)) + c_mech ** 2 * ct)
    rules["supplied_c"] = (d + th, cov[2, 2] * np.outer(one, one) + ct)
    rules["no_refractive_correction"] = (d + c_mech * h[:, 0], with_mech(h[:, 0], -h[:, 0] / (2 * beta ** 1.5)) + c_mech ** 2 * sig_h ** 2 * np.eye(n))
    ratio = h / hf[None, :]
    mean = ratio.mean(axis=1)
    cov_r = sum((sig_h / hf[k]) ** 2 * (np.eye(n) + np.outer(ratio[:, k], ratio[:, k])) for k in range(3)) / 9.0
    rules["optical_ruler_control"] = (mean, cov_r + sx2 * (np.outer(1 - mean, 1 - mean) + np.outer(mean, mean)))
    for name, (m, c) in rules.items():
        out["rules"][name] = {"labels": labels, "x": m.tolist(), "se": np.sqrt(np.diag(c)).tolist(), "covariance": c.tolist()}
    se = float(np.sqrt(cov_t[0, 0] / th_f ** 2 + rel_c2 + 2 * vs * p * p))
    z = float(np.log(c_mech * th_f) / se) if (c_mech * th_f > 0 and np.isfinite(se) and se > 0) else 0.0      # a non-positive vacuum time is unresolved
    cz = design["thresholds"]["call_z"]
    out["speeds"] = {"c_mechanical": c_mech, "c_mechanical_relative_se": float(np.sqrt(rel_c2)), "c_light": 1.0 / th_f, "c_light_relative_se": float(np.sqrt(cov_t[0, 0]) / th_f),
                     "light_over_mechanical": 1.0 / (c_mech * th_f), "ratio_relative_se": se, "z": z, "resolved": bool(se <= design["thresholds"]["resolved_relative_se"]),
                     "light_call": "slower" if z > cz else "faster" if z < -cz else "none", "a": a, "zero_offset": d}
    return out


def main(design_path, inputs_path, out_path):
    design, inputs = json.load(open(design_path)), json.load(open(inputs_path))
    t = inputs["counter_transfer"]
    nu = t["reference_count"] / t["reference_interval"]
    vc = design["counter"]["per_read_variance_cycles2"]
    out = {"lane": "PROBE-0007", "agent": "B", "kind": "frozen forecasts of target stage lengths in site units; target stage counts not read", "counter_rate": nu, "families": {}}
    for fam, sites in inputs["families"].items():
        out["families"][fam] = {site: site_forecast(block, nu, vc, design) for site, block in sites.items()}
    json.dump(out, open(out_path, "w"), indent=1)
    for fam, sites in out["families"].items():
        print("%s: light/mech %s | calls %s" % (fam, " ".join("%.3f±%.3f" % (e["speeds"]["light_over_mechanical"], e["speeds"]["ratio_relative_se"]) for e in sites.values()),
                                               " ".join(e["speeds"]["light_call"] for e in sites.values())))


if __name__ == "__main__":
    main(*sys.argv[1:4])
