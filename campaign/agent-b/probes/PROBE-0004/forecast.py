"""Agent B · PROBE-0004 · public forecast rules for the turning displacement of a launched shuttle.

Usage: python3 forecast.py DESIGN.json INPUTS.json FORECASTS.json

Optical rules (rules_g640.py is an unchanged copy of the PROBE-0002 rules) read ONLY the calibrated index
matrix and the three differential half-transits of each launch.  They never read the launch records.
  candidate_conditioned   G640's joint errors-in-variables rule with shared index-calibration covariance
  rank3_timing_only       three-colour least squares with timing noise alone
  diag_index              per-launch rule with independent index errors
The records rule reads ONLY the launch records and Agent A's T571 law:
  records_additive        K = base + pulse (P + R), x = sqrt(1 + K^2) - 1; covariance from the two supplied
                          fractional offsets (impulse gain, force gain), common to every launch
Additivity call per bench (second stage; reads the optical spans, the records and the additive law): GLS mean
shift of the double-pulse launches against the additive turn.  "shorter" if z < -call_z, "longer" if
z > call_z, otherwise "none".  No stage reading is read anywhere in this file.
"""
import json
import sys
import numpy as np

import rules_g640 as g


def additive(records, design):
    sh = design["shuttle"]
    k = sh["base_impulse"] + sh["pulse_impulse"] * np.asarray(records).sum(axis=1)
    x = np.sqrt(1 + k * k) - 1
    jac = np.stack([k * k / np.sqrt(1 + k * k), -x], axis=1)        # d x / d(fractional impulse gain, fractional force gain)
    return x, jac @ jac.T * sh["supplied_fractional_offset_halfwidth"] ** 2 / 3.0


def call(span, cov, records, design):
    idx = [i for i, r in enumerate(records) if tuple(r) == (1, 1)]
    x_add, _ = additive([records[i] for i in idx], design)
    d = span[idx] - x_add
    w = np.linalg.pinv(cov[np.ix_(idx, idx)], hermitian=True) @ np.ones(len(idx))
    info = float(w.sum())
    if info <= 0:
        return {"shift": None, "se": None, "z": 0.0, "call": "none"}
    shift, se = float(w @ d / info), float(1 / np.sqrt(info))
    z = shift / se
    cz = design["thresholds"]["call_z"]
    return {"shift": shift, "se": se, "z": z, "call": "shorter" if z < -cz else "longer" if z > cz else "none"}


def bracket(index, readings, design):
    """G640's positivity bracket widened by a timing allowance, needed here because some turns are short:
    every component fraction is non-negative, so (u - a)/max N <= x <= (u + a)/min N for each colour."""
    slack, a = design["thresholds"]["bracket_slack_relative"], design["thresholds"]["bracket_timing_sigmas"] * design["timing"]["half_transit_sd"]
    lo = np.max((readings - a) / index.max(axis=1)[None, :], axis=1) * (1 - slack)
    hi = np.min((readings + a) / index.min(axis=1)[None, :], axis=1) * (1 + slack)
    return lo, hi


def main(design_path, inputs_path, out_path):
    design, inputs = json.load(open(design_path)), json.load(open(inputs_path))
    tau = design["thresholds"]["absolute_resolution_target"]
    out = {"lane": "PROBE-0004", "agent": "B", "kind": "frozen forecasts of turning displacements in T571 length units; stage counts not read", "families": {}}
    for fam, benches in inputs["families"].items():
        out["families"][fam] = {}
        for bench, block in benches.items():
            index = np.array(block["calibrated_group_index"])
            labels = sorted(block["half_transits"])
            readings = np.array([block["half_transits"][lab] for lab in labels])
            records = [block["records"][lab] for lab in labels]
            entry = {"labels": labels, "rules": {}}
            for name, rule in (("candidate_conditioned", g.candidate), ("rank3_timing_only", g.rank3), ("diag_index", g.diag_index)):
                mean, cov = rule(index, readings, design)
                se = np.sqrt(np.diag(cov))
                entry["rules"][name] = {"span": mean.tolist(), "se": se.tolist(), "covariance": cov.tolist(),
                                        "absolute_span_resolved": bool(se.max() <= tau), "additivity_call": call(mean, cov, records, design)}
            x, cov = additive(records, design)
            entry["rules"]["records_additive"] = {"span": x.tolist(), "se": np.sqrt(np.diag(cov)).tolist(), "covariance": cov.tolist()}
            lo, hi = bracket(index, readings, design)
            entry["positivity_bracket"] = {"low": lo.tolist(), "high": hi.tolist()}
            ratio = index[:, 1] / index[:, 0]
            entry["calibrated_third_colour_departure"] = float(ratio[2] / ratio[:2].mean() - 1)
            out["families"][fam][bench] = entry
    json.dump(out, open(out_path, "w"), indent=1)
    for fam, benches in out["families"].items():
        c = [e["rules"]["candidate_conditioned"] for e in benches.values()]
        print("%s: candidate max SE per bench %s; resolved %d of %d; calls %s" % (
            fam, " ".join("%.4f" % max(x["se"]) for x in c), sum(x["absolute_span_resolved"] for x in c), len(c),
            " ".join(x["additivity_call"]["call"] for x in c)))


if __name__ == "__main__":
    main(*sys.argv[1:4])
