"""Agent B · PROBE-0007 · evaluator.  Run once after the reveal.

Usage: python3 score.py DESIGN.json INPUTS.json FORECASTS.json SEALED.json OUT.json [PEER_FORECAST.json ...]

Observed stage length of a target: sign (count - home) / |unit - home| in site units, variance one stage read
(the shared zero and pitch are carried by each rule's own covariance).  A target is scored for a rule when the
rule forecast it and its stage read exists; every issued target is counted.  Regions: 99 % chi-square limit at
the realised number of scored targets, forecast plus stage covariance.

A peer forecast file has families -> site -> {"labels", "x", "covariance"} in site units and optionally
"light_call" ("slower" | "faster" | "none").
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


def collect(entries, observed, keep=lambda site: True):
    ds, covs = [], []
    for site, (labels, x, cov, sx2) in entries.items():
        idx = [i for i, lab in enumerate(labels) if lab in observed[site]] if keep(site) else []
        if idx:
            ds.append(np.array([observed[site][labels[i]] for i in idx]) - np.asarray(x)[idx])
            covs.append(np.asarray(cov)[np.ix_(idx, idx)] + sx2 * np.eye(len(idx)))
    return (np.concatenate(ds), block_diag(covs)) if ds else (np.zeros(0), np.zeros((0, 0)))


def main(design_path, inputs_path, forecasts_path, sealed_path, out_path, *peers):
    design, inputs, fc, sealed = (json.load(open(p)) for p in (design_path, inputs_path, forecasts_path, sealed_path))
    level = design["thresholds"]["joint_region_level"]
    out = {"lane": "PROBE-0007", "agent": "B", "kind": "simulation score", "families": {}, "sites": {}, "peers": {}}
    observed, truth, count = {}, {}, {"issued_targets": 0, "stage_missing": 0, "without_three_transits": 0, "scored_by_candidate": 0}
    for fam in design["families"]:
        for site, block in inputs["families"][fam].items():
            span = block["unit_fiducial_count"] - block["home_fiducial_count"]
            sec = sealed["families"][fam][site]
            truth[site] = sec
            observed[site] = {lab: float(np.sign(span) * (t["stage_count"] - block["home_fiducial_count"]) / abs(span)) for lab, t in sec["targets"].items() if t["stage_count"] is not None}
            count["issued_targets"] += len(block["targets"])
            count["stage_missing"] += len(block["targets"]) - len(observed[site])
            count["without_three_transits"] += len(fc["families"][fam][site]["targets_without_three_transits"])
    one_speed = lambda s: truth[s]["light_ratio"] == 1.0
    unit_light = lambda s: truth[s]["c_light"] == 1.0

    def entries(fam, rule, source=None):
        if source is None:
            return {s: (e["rules"][rule]["labels"], e["rules"][rule]["x"], e["rules"][rule]["covariance"], e["stage_read_variance"]) for s, e in fc["families"][fam].items()}
        return {s: (e["labels"], e["x"], e["covariance"], fc["families"][fam][s]["stage_read_variance"]) for s, e in source["families"].get(fam, {}).items()}

    for fam in design["families"]:
        res = {r: region(*collect(entries(fam, r), observed), level) for r in design["rules"]}
        res["candidate_at_one_speed_sites"] = region(*collect(entries(fam, "candidate_one_speed"), observed, one_speed), level)
        res["candidate_at_two_speed_sites"] = region(*collect(entries(fam, "candidate_one_speed"), observed, lambda s: not one_speed(s)), level)
        res["supplied_c_where_light_speed_is_1"] = region(*collect(entries(fam, "supplied_c"), observed, unit_light), level)
        res["supplied_c_where_light_speed_is_not_1"] = region(*collect(entries(fam, "supplied_c"), observed, lambda s: not unit_light(s)), level)
        out["families"][fam] = res
        count["scored_by_candidate"] += res["candidate_one_speed"]["n"]
        for site, e in fc["families"][fam].items():
            sec, sp = truth[site], e["speeds"]
            t_call = "none" if sec["light_ratio"] == 1.0 else ("slower" if sec["light_ratio"] < 1 else "faster")
            out["sites"][site] = {"family": fam, "true_c_mechanical": sec["c"], "true_light_over_mechanical": sec["light_ratio"], "true_density": sec["density"],
                                  "fit_c_mechanical": sp["c_mechanical"], "fit_c_light": sp["c_light"], "fit_light_over_mechanical": sp["light_over_mechanical"],
                                  "ratio_relative_se": sp["ratio_relative_se"], "resolved": sp["resolved"], "light_call": sp["light_call"], "z": sp["z"],
                                  "call_correct": sp["light_call"] == t_call, "false_call": sp["light_call"] != "none" and sp["light_call"] != t_call}
        for peer in peers:
            pf = json.load(open(peer))
            ent = entries(fam, None, pf)
            if ent:
                out["peers"].setdefault(peer.split("/")[-1], {})[fam] = dict(
                    all=region(*collect(ent, observed), level), one_speed_sites=region(*collect(ent, observed, one_speed), level),
                    two_speed_sites=region(*collect(ent, observed, lambda s: not one_speed(s)), level),
                    calls={s: e.get("light_call") for s, e in pf["families"][fam].items()})
    out["counts"] = count
    fam, sites = out["families"], out["sites"]
    by = lambda f: [v for v in sites.values() if v["family"] == f]
    checks = {
        "K1_optical_ruler_control_inside_on_every_family": all(fam[f]["optical_ruler_control"]["inside"] for f in design["families"]),
        "K2_W_candidate_inside_at_one_speed_sites_and_outside_at_two_speed_sites": fam["W"]["candidate_at_one_speed_sites"]["inside"] and not fam["W"]["candidate_at_two_speed_sites"]["inside"],
        "K3_W_calls_all_correct_and_no_false_call_anywhere": all(v["call_correct"] for v in by("W")) and not any(v["false_call"] for v in sites.values()),
        "K4_Z_candidate_inside_and_no_site_resolved": fam["Z"]["candidate_one_speed"]["inside"] and not any(v["resolved"] for v in by("Z")),
        "K5_no_refractive_correction_outside_on_every_family": not any(fam[f]["no_refractive_correction"]["inside"] for f in design["families"]),
        "K6_W_supplied_c_outside_where_light_speed_is_not_1": not fam["W"]["supplied_c_where_light_speed_is_not_1"]["inside"],
        "K7_I_candidate_inside_at_one_speed_sites": fam["I"]["candidate_at_one_speed_sites"]["inside"],
    }
    out["checks"] = checks
    forecast_ok = (checks["K1_optical_ruler_control_inside_on_every_family"] and fam["W"]["candidate_at_one_speed_sites"]["inside"] and fam["Z"]["candidate_one_speed"]["inside"]
                   and checks["K7_I_candidate_inside_at_one_speed_sites"] and not any(v["false_call"] for v in sites.values()))
    out["verdict"] = ("PASS: where launches and dispersion resolve both speeds, the instruments tell sites where light keeps the mechanical speed from sites where it does not, and say so where they cannot"
                      if all(checks.values()) else "FAIL-FORECAST" if not forecast_ok else "FAIL-DISCRIMINATION")
    json.dump(out, open(out_path, "w"), indent=1)
    lines = [out["verdict"]]
    for f in design["families"]:
        r = fam[f]
        lines.append("  %s  one-speed sites %.1f/%.1f%s  two-speed %.1f/%.1f%s  control %.1f/%.1f%s  no-medium %.0f%s  supplied-c(not 1) %.1f/%.1f%s | %s" % (
            f, r["candidate_at_one_speed_sites"]["chi2"], r["candidate_at_one_speed_sites"]["limit"], "" if r["candidate_at_one_speed_sites"]["inside"] else "*",
            r["candidate_at_two_speed_sites"]["chi2"], r["candidate_at_two_speed_sites"]["limit"], "" if r["candidate_at_two_speed_sites"]["inside"] else "*",
            r["optical_ruler_control"]["chi2"], r["optical_ruler_control"]["limit"], "" if r["optical_ruler_control"]["inside"] else "*",
            r["no_refractive_correction"]["chi2"], "" if r["no_refractive_correction"]["inside"] else "*",
            r["supplied_c_where_light_speed_is_not_1"]["chi2"], r["supplied_c_where_light_speed_is_not_1"]["limit"], "" if r["supplied_c_where_light_speed_is_not_1"]["inside"] else "*",
            " ".join("%s(%.3f,se%.3f)" % (v["light_call"], v["true_light_over_mechanical"], v["ratio_relative_se"]) for v in by(f))))
    lines.append("  counts: %s" % count)
    lines.append("  checks: %s" % {k.split("_")[0]: v for k, v in checks.items()})
    for name, p in out["peers"].items():
        lines.append("  peer %s: %s" % (name, {f: (round(v["one_speed_sites"]["chi2"], 1), v["one_speed_sites"]["inside"], round(v["two_speed_sites"]["chi2"], 1), v["two_speed_sites"]["inside"]) for f, v in p.items()}))
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:])
