"""Agent B · PROBE-0005 · evaluator.  Run once after the reveal.

Usage: python3 score.py DESIGN.json INPUTS.json FORECASTS.json SEALED.json OUT.json [PEER_FORECAST.json ...]

Observed stage length of a held-out launch: sign (count - home) / |unit - home| in site units; variance one stage
read, p^2 v.  The home read and the pitch are shared with the calibration launches of the same site and are
carried by each fitted rule (zero offset, scale), so they are not added again.  A launch is scored for a rule
when the rule forecast it and its stage read exists.  Regions: 99 % chi-square limit at the realised number of
scored launches.  Every issued held-out launch is counted, scored or not.

A peer forecast file has families -> site -> {"labels", "x", "covariance"} in site units, optionally "c_call"
("lower" | "higher" | "none") and "drive_call" ("raised" | "lowered" | "none").
"""
import json
import sys
import numpy as np
from scipy.stats import chi2 as chi2_dist


def block_diag(blocks):
    n = sum(len(b) for b in blocks)
    out, i = np.zeros((n, n)), 0
    for b in blocks:
        out[i:i + len(b), i:i + len(b)] = b
        i += len(b)
    return out


def region(d, cov, level):
    if len(d) == 0:
        return {"n": 0, "chi2": 0.0, "limit": 0.0, "inside": True, "max_abs_residual": 0.0, "rms_residual": 0.0}
    q = float(d @ np.linalg.solve(cov, d))
    limit = float(chi2_dist.ppf(level, len(d)))
    return {"n": len(d), "chi2": q, "limit": limit, "inside": q <= limit, "max_abs_residual": float(np.abs(d).max()), "rms_residual": float(np.sqrt((d ** 2).mean()))}


def collect(entries, observed, keep=lambda site, label: True):
    """entries: site -> (labels, x, covariance, stage variance).  Returns residuals and covariance over kept, observed launches."""
    ds, covs = [], []
    for site, (labels, x, cov, sx2) in entries.items():
        idx = [i for i, lab in enumerate(labels) if lab in observed[site] and keep(site, lab)]
        if idx:
            ds.append(np.array([observed[site][labels[i]] for i in idx]) - np.asarray(x)[idx])
            covs.append(np.asarray(cov)[np.ix_(idx, idx)] + sx2 * np.eye(len(idx)))
    return (np.concatenate(ds), block_diag(covs)) if ds else (np.zeros(0), np.zeros((0, 0)))


def main(design_path, inputs_path, forecasts_path, sealed_path, out_path, *peers):
    design, inputs, fc, sealed = (json.load(open(p)) for p in (design_path, inputs_path, forecasts_path, sealed_path))
    th = design["thresholds"]
    level = th["joint_region_level"]
    out = {"lane": "PROBE-0005", "agent": "B", "kind": "simulation score", "families": {}, "sites": {}, "peers": {}}
    observed, truth, count = {}, {}, {"issued_heldout": 0, "stage_missing": 0, "counter_missing": 0, "scored_by_candidate": 0}
    for fam in design["families"]:
        for site, block in inputs["families"][fam].items():
            span = block["unit_fiducial_count"] - block["home_fiducial_count"]
            sec = sealed["families"][fam][site]
            truth[site] = sec
            observed[site] = {lab: float(np.sign(span) * (sec["launches"][lab]["stage_count"] - block["home_fiducial_count"]) / abs(span))
                              for lab in block["heldout"] if sec["launches"][lab]["stage_count"] is not None}
            count["issued_heldout"] += len(block["heldout"])
            count["stage_missing"] += len(block["heldout"]) - len(observed[site])
            count["counter_missing"] += sum(v["counter"] is None for v in block["heldout"].values())
    rules = ("candidate_hyperbolic", "newtonian", "supplied_c", "records_class_mean")

    def entries(fam, rule, source=None):
        src = source or fc
        if source is None:
            return {site: (e["rules"][rule]["labels"], e["rules"][rule]["x"], e["rules"][rule]["covariance"], e["stage_read_variance"]) for site, e in src["families"][fam].items()}
        return {site: (e["labels"], e["x"], e["covariance"], fc["families"][fam][site]["stage_read_variance"]) for site, e in src["families"].get(fam, {}).items()}

    def after_change(site, label):
        sec = truth[site]
        return sec["launches"][label]["pulse_gain"] != 1.0 and sum(inputs["families"][site[0]][site]["heldout"][label]["command"]) > 0

    for fam in design["families"]:
        res = {}
        for rule in rules:
            res[rule] = region(*collect(entries(fam, rule), observed), level)
        res["supplied_c_at_sites_with_c_1"] = region(*collect(entries(fam, "supplied_c"), observed, lambda s_, l_: truth[s_]["c"] == 1.0), level)
        res["supplied_c_at_sites_with_c_off"] = region(*collect(entries(fam, "supplied_c"), observed, lambda s_, l_: truth[s_]["c"] != 1.0), level)
        res["records_unchanged_drive"] = region(*collect(entries(fam, "records_class_mean"), observed, lambda s_, l_: not after_change(s_, l_)), level)
        res["records_after_drive_change"] = region(*collect(entries(fam, "records_class_mean"), observed, after_change), level)
        out["families"][fam] = res
        count["scored_by_candidate"] += res["candidate_hyperbolic"]["n"]
        for site, e in fc["families"][fam].items():
            sec, f = truth[site], e["fit"]
            c_truth = "none" if sec["c"] == 1.0 else ("lower" if sec["c"] < 1 else "higher")
            d_truth = "none" if sec["late_gain"] == 1.0 else ("raised" if sec["late_gain"] > 1 else "lowered")
            out["sites"][site] = {"family": fam, "true_c": sec["c"], "true_a": sec["a"], "true_late_gain": sec["late_gain"], "fit_c": f["c"], "fit_c_relative_se": f["c_relative_se"],
                                  "fit_a": f["a"], "c_resolved": f["c_resolved"], "c_call": f["c_call"], "c_call_correct": f["c_call"] == c_truth,
                                  "c_false_call": f["c_call"] != "none" and f["c_call"] != c_truth, "delta_chi2_against_supplied_c": f["delta_chi2_against_supplied_c"],
                                  "drive_call": e["drive_call"]["call"], "drive_call_correct": e["drive_call"]["call"] == d_truth,
                                  "drive_gain_estimate": e["drive_call"]["pulse_gain_ratio_estimate"]}
        for peer in peers:
            pf = json.load(open(peer))
            name = peer.split("/")[-1]
            ent = entries(fam, None, pf)
            if ent:
                out["peers"].setdefault(name, {})[fam] = dict(region(*collect(ent, observed), level),
                                                               calls={site: {"c_call": e.get("c_call"), "drive_call": e.get("drive_call")} for site, e in pf["families"][fam].items()})
    out["counts"] = count
    fam, sites = out["families"], out["sites"]
    by = lambda f: [v for v in sites.values() if v["family"] == f]
    rec_ok = region(*[np.concatenate(z) if i == 0 else block_diag(z) for i, z in enumerate(zip(*[collect(entries(f, "records_class_mean"), observed, lambda s_, l_: not after_change(s_, l_)) for f in design["families"]]))], level)
    rec_bad = region(*[np.concatenate(z) if i == 0 else block_diag(z) for i, z in enumerate(zip(*[collect(entries(f, "records_class_mean"), observed, after_change) for f in design["families"]]))], level)
    out["records_all_families"] = {"unchanged_drive": rec_ok, "after_drive_change": rec_bad}
    checks = {
        "C1_R_candidate_inside_and_c_resolved": fam["R"]["candidate_hyperbolic"]["inside"] and all(v["c_resolved"] for v in by("R")),
        "C2_M_candidate_inside": fam["M"]["candidate_hyperbolic"]["inside"],
        "C3_N_candidate_inside_and_c_unresolved": fam["N"]["candidate_hyperbolic"]["inside"] and not any(v["c_resolved"] for v in by("N")),
        "C4_newtonian_outside_on_R_and_M": (not fam["R"]["newtonian"]["inside"]) and (not fam["M"]["newtonian"]["inside"]),
        "C5_supplied_c_inside_where_c_is_1_and_outside_where_not_on_R": fam["R"]["supplied_c_at_sites_with_c_1"]["inside"] and not fam["R"]["supplied_c_at_sites_with_c_off"]["inside"],
        "C6_c_calls_all_correct_on_R_and_no_false_call_anywhere": all(v["c_call_correct"] for v in by("R")) and not any(v["c_false_call"] for v in sites.values()),
        "C7_records_rule_inside_before_and_outside_after_drive_change": rec_ok["inside"] and not rec_bad["inside"],
        "C8_drive_calls_all_correct": all(v["drive_call_correct"] for v in sites.values()),
    }
    out["checks"] = checks
    forecast_ok = (fam["R"]["candidate_hyperbolic"]["inside"] and fam["M"]["candidate_hyperbolic"]["inside"] and fam["N"]["candidate_hyperbolic"]["inside"]
                   and not any(v["c_false_call"] for v in sites.values()))
    out["verdict"] = ("PASS: stage and counter identify the invariant speed where launches are fast enough, say so where they are not, and predict held-out turns through a drive change"
                      if all(checks.values()) else "FAIL-FORECAST" if not forecast_ok else "FAIL-DISCRIMINATION")
    json.dump(out, open(out_path, "w"), indent=1)
    lines = [out["verdict"]]
    for f in design["families"]:
        lines.append("  %s  " % f + "  ".join("%s %.1f/%.1f%s" % (r.split("_")[0], fam[f][r]["chi2"], fam[f][r]["limit"], "" if fam[f][r]["inside"] else "*") for r in rules)
                     + "  | c: " + " ".join("%s(%.3f)" % (v["c_call"], v["true_c"]) for v in by(f)))
    lines.append("  supplied c on R: c=1 sites %.1f/%.1f, c-off sites %.1f/%.1f" % (fam["R"]["supplied_c_at_sites_with_c_1"]["chi2"], fam["R"]["supplied_c_at_sites_with_c_1"]["limit"],
                                                                                 fam["R"]["supplied_c_at_sites_with_c_off"]["chi2"], fam["R"]["supplied_c_at_sites_with_c_off"]["limit"]))
    lines.append("  records rule: unchanged %.1f/%.1f (n=%d), after change %.1f/%.1f (n=%d)" % (rec_ok["chi2"], rec_ok["limit"], rec_ok["n"], rec_bad["chi2"], rec_bad["limit"], rec_bad["n"]))
    lines.append("  counts: %s" % count)
    lines.append("  checks: %s" % {k.split("_")[0]: v for k, v in checks.items()})
    for name, p in out["peers"].items():
        lines.append("  peer %s: %s" % (name, {f: (round(v["chi2"], 1), round(v["limit"], 1), v["inside"], v["n"]) for f, v in p.items()}))
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:])
