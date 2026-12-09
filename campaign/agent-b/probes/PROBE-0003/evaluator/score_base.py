"""Agent B · PROBE-0001 · public, frozen scoring rule.

Usage:
  python3 score.py --raw RAW.json --derived DERIVED.json --draws DRAWS.npz --design DESIGN.json \
      --outcomes OUTCOMES.json --hidden HIDDEN.json --out SCORE.json  FORECAST.json [FORECAST.json ...]

Each FORECAST.json follows schema/prediction.schema.json (one model at top level or a "models"
dictionary).  All probabilities are response-corrected and refer to ISSUED trials.

Registered echo (B218 targets, unchanged): vector (dark, one_recoil) for H01..H10, 20 coordinates.
Added challenge observable: dark port of the quadrature echo (active arm advanced by +pi/2), 10 coordinates.

Frozen decisions (design.json):
  * observed covariance: parametric bootstrap over the holdout multinomials together with the joint
    reader-response draws that also produced the derived inputs
  * a forecast is inside a region when r' (S_obs + S_forecast)^-1 r <= chi2(0.99, dof)
  * a marginal whose combined standard uncertainty exceeds 0.003 makes the test inconclusive
  * challenge thresholds T1..T6 as listed in protocol.md
Nominal public rivals computed here from the derived inputs (registered echo only):
  R1_nominal  dark = q b^2 (1-|kappa|_tomo)/2, one_recoil = q a^2 b^2 (1-|kappa|_tomo)
  R2_nominal  the same with |kappa| := 0
"""
import argparse
import json
import numpy as np

import instrument as ins

A2, B2 = 1.0 / 9.0, 8.0 / 9.0
ECHO = ("dark", "one_recoil")


def observed(outcomes, labels, response_point, response_draws, seed):
    """Per setting: dark, one_recoil, dark_and_one (registered echo), dark_quadrature."""
    pooled = {lab: np.asarray(outcomes["settings"][lab]["holdout_counts_by_switch"]).sum(axis=0) for lab in labels}
    pooled_q = {lab: np.asarray(outcomes["settings"][lab]["quadrature_counts_by_switch"]).sum(axis=0) for lab in labels}

    def vector(c0, cq, response):
        return np.append(ins.marginals(ins.unfold(c0, response)), ins.marginals(ins.unfold(cq, response))[0])

    point = np.concatenate([vector(pooled[lab], pooled_q[lab], response_point) for lab in labels])
    rng = np.random.Generator(np.random.PCG64(seed))
    sims = np.zeros((response_draws.shape[0], point.size))
    for b in range(response_draws.shape[0]):
        sims[b] = np.concatenate([vector(rng.multinomial(int(pooled[lab].sum()), pooled[lab] / pooled[lab].sum()),
                                         rng.multinomial(int(pooled_q[lab].sum()), pooled_q[lab] / pooled_q[lab].sum()),
                                         response_draws[b]) for lab in labels])
    return point, np.cov(sims, rowvar=False), pooled, pooled_q


def nominal_rival(kind, labels, raw, names, point, draws):
    index = {n: i for i, n in enumerate(names)}

    def rows(values):
        out = []
        for lab in labels:
            frac = np.array(raw["settings"][lab]["holdout_switch_counts"], dtype=float)
            frac /= frac.sum()
            q = frac[0] * values["q_bisector:s0"] + frac[1] * values["q_bisector:s1"]
            k = values[lab + ":abs_kappa_tomo"] if kind == "R1_nominal" else 0.0
            out += [q * B2 * (1 - k) / 2, q * A2 * B2 * (1 - k)]
        return np.array(out)

    sims = np.array([rows({n: draws[b, i] for n, i in index.items()}) for b in range(draws.shape[0])])
    return {"echo": (rows(point), np.cov(sims, rowvar=False))}


def read_forecasts(paths, labels):
    out = {}
    for path in paths:
        doc = json.load(open(path))
        models = doc.get("models") or {doc.get("model", path): doc}
        for name, model in models.items():
            entry = {}
            mean = np.array([model["settings"][lab][o] for lab in labels for o in ECHO])
            if "covariance" in model:
                order = model["covariance"]["order"]
                pick = [order.index(lab + ":" + o) for lab in labels for o in ECHO]
                cov = np.array(model["covariance"]["matrix"])[np.ix_(pick, pick)]
            else:
                cov = np.diag(np.concatenate([np.array(model["settings"][lab]["se"][:2]) ** 2 for lab in labels]))
            entry["echo"] = (mean, cov)
            if all("dark_and_one" in model["settings"][lab] for lab in labels):
                entry["both"] = np.array([model["settings"][lab]["dark_and_one"] for lab in labels])
            if all("dark_quadrature" in model["settings"][lab] for lab in labels):
                mean_q = np.array([model["settings"][lab]["dark_quadrature"] for lab in labels])
                if "covariance_quadrature" in model:
                    order = model["covariance_quadrature"]["order"]
                    pick = [order.index(lab + ":dark_quadrature") for lab in labels]
                    cov_q = np.array(model["covariance_quadrature"]["matrix"])[np.ix_(pick, pick)]
                else:
                    cov_q = np.diag(np.array([model["settings"][lab]["se"][3] for lab in labels]) ** 2)
                entry["quadrature"] = (mean_q, cov_q)
            out["%s:%s" % (doc.get("agent", "?"), name)] = entry
    return out


def quad(delta, cov):
    delta = np.atleast_1d(delta)
    return float(delta @ np.linalg.solve(np.atleast_2d(cov), delta))


def main():
    ap = argparse.ArgumentParser()
    for flag in ("raw", "derived", "draws", "design", "outcomes", "hidden", "out"):
        ap.add_argument("--" + flag, required=True)
    ap.add_argument("forecasts", nargs="*")
    args = ap.parse_args()
    raw, derived, design = (json.load(open(p)) for p in (args.raw, args.derived, args.design))
    outcomes, hidden = json.load(open(args.outcomes)), json.load(open(args.hidden))
    npz = np.load(args.draws)
    names, draws = [str(n) for n in npz["names"]], npz["draws"]
    labels = sorted(raw["settings"])
    n_lab = len(labels)
    thr, tgt = design["challenge_thresholds"], design["targets"]
    response_point = np.array(derived["response_matrix_recorded_by_latent"])
    y4, cov4, pooled, pooled_q = observed(outcomes, labels, response_point, npz["response"], design["bootstrap"]["score_seed"])
    echo_idx = [4 * i + j for i in range(n_lab) for j in (0, 1)]
    quad_idx = [4 * i + 3 for i in range(n_lab)]
    y, cov_y = y4[echo_idx], cov4[np.ix_(echo_idx, echo_idx)]
    yq, cov_yq = y4[quad_idx], cov4[np.ix_(quad_idx, quad_idx)]
    member = {lab: hidden["settings"][lab]["member"] for lab in labels}
    by_member = {m: lab for lab, m in member.items()}
    pos = {lab: i for i, lab in enumerate(labels)}

    forecasts = read_forecasts(args.forecasts, labels)
    for kind in ("R1_nominal", "R2_nominal"):
        forecasts["B:" + kind] = nominal_rival(kind, labels, raw, names, derived["point"], draws)

    score = {"lane": "PROBE-0001", "agent": "B", "kind": "simulation score", "labels": labels, "member_of_label": member,
             "observed": {lab: {"dark": y4[4 * i], "one_recoil": y4[4 * i + 1], "dark_and_one": y4[4 * i + 2], "dark_quadrature": y4[4 * i + 3],
                                "se": np.sqrt(np.diag(cov4)[4 * i:4 * i + 4]).tolist(),
                                "issued_counts_3x3": pooled[lab].tolist(), "quadrature_issued_counts_3x3": pooled_q[lab].tolist()}
                          for i, lab in enumerate(labels)},
             "forecasts": {}, "thresholds": thr, "targets": tgt}

    for key, entry in forecasts.items():
        mean, cov_f = entry["echo"]
        total = cov_y + cov_f
        resid = y - mean
        combined = np.sqrt(np.diag(total))
        stat = quad(resid, total)
        rec = {"joint_chi2": stat, "joint_limit": tgt["joint_region_chi2"], "inside_joint_99": bool(stat <= tgt["joint_region_chi2"]),
               "max_combined_se": float(combined.max()),
               "uncertainty_target_met": bool(combined.max() <= tgt["combined_standard_uncertainty_per_marginal"]),
               "residual": {lab: resid[2 * i:2 * i + 2].tolist() for i, lab in enumerate(labels)},
               "per_setting_chi2_2dof": {lab: quad(resid[2 * i:2 * i + 2], total[2 * i:2 * i + 2, 2 * i:2 * i + 2]) for i, lab in enumerate(labels)},
               "max_abs_residual": float(abs(resid).max())}
        if "both" in entry:
            rec["coincidence_residual"] = {lab: float(y4[4 * i + 2] - entry["both"][i]) for i, lab in enumerate(labels)}
        if "quadrature" in entry:
            mean_q, cov_fq = entry["quadrature"]
            total_q = cov_yq + cov_fq
            resid_q = yq - mean_q
            stat_q = quad(resid_q, total_q)
            rec["quadrature"] = {"joint_chi2": stat_q, "joint_limit": tgt["quadrature_region_chi2"],
                                 "inside_joint_99": bool(stat_q <= tgt["quadrature_region_chi2"]),
                                 "max_combined_se": float(np.sqrt(np.diag(total_q)).max()),
                                 "residual": {lab: float(resid_q[i]) for i, lab in enumerate(labels)}}
        score["forecasts"][key] = rec

    # informative: coincidence against half of the recoil marginal (exact only for a fully polarised source)
    g = np.array([0.0, -0.5, 1.0])
    score["coincidence_minus_half_recoil"] = {lab: {"value": float(g @ y4[4 * i:4 * i + 3]),
                                                    "se": float(np.sqrt(g @ cov4[4 * i:4 * i + 3, 4 * i:4 * i + 3] @ g))} for i, lab in enumerate(labels)}

    # missing-record sensitivity on the registered dark marginal
    sens = {}
    for i, lab in enumerate(labels):
        c = pooled[lab].astype(float)
        n = c.sum()
        cc = [0, 1, 3, 4]
        pi_cc = ins.unfold(c[cc], response_point[cc] / response_point[cc].sum(axis=0))
        sens[lab] = {"primary_dark": float(y4[4 * i]), "complete_case_dark": float(pi_cc[1] + pi_cc[3]),
                     "raw_bounds_dark": [float(c[3:6].sum() / n), float((c[3:6].sum() + c[6:9].sum()) / n)],
                     "any_missing_fraction": float((c[2] + c[5] + c[6:9].sum()) / n)}
    score["missing_record_sensitivity"] = sens

    # ---- challenge thresholds --------------------------------------------
    idx = {n: i for i, n in enumerate(names)}
    cov_in = np.array(derived["covariance"])
    diff2 = np.array([[1, 0, -1, 0], [0, 1, 0, -1.0]])

    def kappa_pair(m1, m2):
        l1, l2 = by_member[m1], by_member[m2]
        cols = [idx[l1 + ":kappa_re"], idx[l1 + ":kappa_im"], idx[l2 + ":kappa_re"], idx[l2 + ":kappa_im"]]
        v = np.array([derived["point"][names[c]] for c in cols])
        return quad(diff2 @ v, diff2 @ cov_in[np.ix_(cols, cols)] @ diff2.T)

    def echo_pair(m1, m2, reference=None):
        i1, i2 = pos[by_member[m1]], pos[by_member[m2]]
        cols = [2 * i1, 2 * i1 + 1, 2 * i2, 2 * i2 + 1]
        delta = diff2 @ y[cols]
        cov = diff2 @ cov_y[np.ix_(cols, cols)] @ diff2.T
        if reference is not None:
            mean, cov_f = reference
            delta = delta - diff2 @ mean[cols]
            cov = cov + diff2 @ cov_f[np.ix_(cols, cols)] @ diff2.T
        return quad(delta, cov), delta.tolist()

    def quadrature_pair(m1, m2):
        i1, i2 = pos[by_member[m1]], pos[by_member[m2]]
        delta = yq[i1] - yq[i2]
        var = cov_yq[i1, i1] + cov_yq[i2, i2] - 2 * cov_yq[i1, i2]
        return float(delta * delta / var), float(delta)

    r1 = forecasts["B:R1_nominal"]["echo"][0]
    classes = {}
    for lab in labels:
        classes.setdefault(hidden["settings"][lab]["tomogram_class"], []).append(lab)
    t1 = {cls: float(max(abs(r1[2 * pos[a] + j] - r1[2 * pos[b] + j]) for a in labs for b in labs for j in (0, 1))) for cls, labs in classes.items()}
    separate = [("U-E", "U-K1"), ("U-E", "U-K2"), ("P-E", "P-K"), ("U-K2q", "U-Dq")]
    t2 = {"%s|%s" % p: kappa_pair(*p) for p in separate + [("U-K2", "U-D")]}
    t3 = {}
    for p in separate:
        stat, delta = echo_pair(*p)
        t3["%s|%s" % p] = {"chi2_2dof": stat, "difference": delta, "half_gap_dark_lower_bound": abs(delta[0]) / 2}
    null_reference = forecasts["B:R2_fixed_record"]["echo"] if "B:R2_fixed_record" in forecasts else forecasts["B:R2_nominal"]["echo"]
    null_stat, null_delta = echo_pair("O-E", "O-K", null_reference)
    info_stat, info_delta = echo_pair("U-K2", "U-D")
    q_stat, q_delta = quadrature_pair("U-K2", "U-D")
    cand = score["forecasts"].get("B:candidate")
    registered = {k: v for k, v in score["forecasts"].items() if k.startswith("B:R1") or k.startswith("B:R2")}
    r3 = score["forecasts"].get("B:R3_real_part")
    checks = {
        "T1_matched_on_original_calibration": {"max_rival_difference_by_class": t1, "pass": bool(max(t1.values()) <= thr["T1_matched_calibration_max_rival_difference"])},
        "T2_phase_instrument_separates": {"chi2_2dof": t2, "pass": bool(min(t2.values()) >= thr["T2_kappa_separation_min_chi2_2dof"])},
        "T3_echo_outputs_separate": {"pairs": t3, "pass": bool(min(v["chi2_2dof"] for v in t3.values()) >= thr["T3_echo_separation_min_chi2_2dof"])},
        "T3_null_orthogonal_pair": {"chi2_2dof": null_stat, "difference_minus_reference": null_delta, "pass": bool(null_stat <= thr["T3_null_pair_max_chi2_2dof"])},
        "T4_candidate_inside_and_registered_rivals_outside": {
            "candidate_inside": None if cand is None else cand["inside_joint_99"],
            "rivals_outside": {k: bool(not v["inside_joint_99"]) for k, v in registered.items()},
            "pass": None if cand is None else bool(cand["inside_joint_99"] and all(not v["inside_joint_99"] for v in registered.values()))},
        "T5_quadrature_echo_candidate_inside": {
            "candidate_chi2_10dof": None if cand is None else cand["quadrature"]["joint_chi2"],
            "pass": None if cand is None else bool(cand["quadrature"]["inside_joint_99"])},
        "T6_quadrature_separates_coherent_from_incoherent_kick": {
            "pair_U-K2|U-D_chi2_1dof": q_stat, "difference": q_delta,
            "real_part_rival_chi2_10dof": None if r3 is None else r3["quadrature"]["joint_chi2"],
            "pass": None if r3 is None else bool(q_stat >= thr["T6_quadrature_pair_min_chi2_1dof"] and not r3["quadrature"]["inside_joint_99"])},
        "informative_registered_echo_coherent_vs_incoherent_kick": {
            "pair_U-K2|U-D_chi2_2dof": info_stat, "difference": info_delta,
            "real_part_rival_registered_chi2_20dof": None if r3 is None else r3["joint_chi2"],
            "real_part_rival_inside_registered_region": None if r3 is None else r3["inside_joint_99"]},
    }
    score["challenge"] = checks
    required = [k for k in checks if k.startswith("T")]
    if cand is None or r3 is None:
        verdict = "PENDING: Agent B sealed forecast not supplied"
    elif not (cand["uncertainty_target_met"] and cand["quadrature"]["max_combined_se"] <= tgt["combined_standard_uncertainty_per_marginal"]):
        verdict = "INCONCLUSIVE: combined uncertainty target missed"
    elif not cand["inside_joint_99"]:
        verdict = "FAIL-FORECAST: phase-calibrated candidate outside the registered joint 99% region"
    elif not all(checks[k]["pass"] for k in required):
        verdict = "FAIL-DISCRIMINATION: missed " + ", ".join(k for k in required if not checks[k]["pass"])
    else:
        verdict = "PASS: the phase-sensitive calibration separates matched-tomogram preparations and its forecast holds"
    score["verdict"] = verdict
    json.dump(score, open(args.out, "w"), indent=1)
    print(verdict)
    for key, v in score["forecasts"].items():
        extra = "" if "quadrature" not in v else "   quadrature chi2 %9.2f (limit %.2f)" % (v["quadrature"]["joint_chi2"], v["quadrature"]["joint_limit"])
        print("  %-20s registered chi2 %9.2f (limit %.2f)  max SE %.5f%s" % (key, v["joint_chi2"], v["joint_limit"], v["max_combined_se"], extra))


if __name__ == "__main__":
    main()
