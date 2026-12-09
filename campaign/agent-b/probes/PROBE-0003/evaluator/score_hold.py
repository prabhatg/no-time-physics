"""Agent B · PROBE-0003 · public, frozen scoring rule.

Usage:
  python3 score_hold.py --raw RAW.json --derived DERIVED.json --draws DRAWS.npz --design DESIGN.json \
      --outcomes OUTCOMES.json --hidden HIDDEN.json --out SCORE.json  FORECAST.json [FORECAST.json ...]

Blinded holds H01..H12: registered echo vector (dark, one_recoil), 24 coordinates; quadrature dark, 12 coordinates.
Reference holds R1..R5 (public outcomes): registered echo, 10 coordinates, used only to ask whether a rule fits the calibration.
A forecast is inside a region when r' (S_obs + S_forecast)^-1 r <= chi2(0.99, dof).  Observed covariance: parametric bootstrap
with the shared reader-response draws (score_base.observed, the PROBE-0001 estimator).

Checks (protocol.md):
  C1 candidate inside the registered and the quadrature region, combined SE <= 0.003
  C2 contact-only rule outside the registered region
  C3 real-part dephasing rule outside the registered region (its fit to the reference holds is reported without threshold)
  C4 sign-blind rule outside the quadrature region (its registered statistic is reported without threshold)
Reported without threshold: the echo phase read back from the two ports against rho x Ramsey phase.
"""
import argparse
import json
import numpy as np

import score_base as sb


def region(y, cov_y, mean, cov_f, limit):
    resid = y - mean
    total = cov_y + cov_f
    stat = sb.quad(resid, total)
    return {"chi2": stat, "limit": limit, "inside": bool(stat <= limit), "max_combined_se": float(np.sqrt(np.diag(total)).max()),
            "max_abs_residual": float(abs(resid).max())}


def main():
    ap = argparse.ArgumentParser()
    for flag in ("raw", "derived", "draws", "design", "outcomes", "hidden", "out"):
        ap.add_argument("--" + flag, required=True)
    ap.add_argument("forecasts", nargs="*")
    a = ap.parse_args()
    raw, derived, design = (json.load(open(p)) for p in (a.raw, a.derived, a.design))
    outcomes, hidden = json.load(open(a.outcomes)), json.load(open(a.hidden))
    npz = np.load(a.draws)
    tgt = design["targets"]
    response = np.array(derived["response_matrix_recorded_by_latent"])
    holds, refs = sorted(raw["settings"]), ["R1", "R2", "R3", "R4", "R5"]
    y4, cov4, _, _ = sb.observed(outcomes, holds, response, npz["response"], design["bootstrap"]["score_seed"])
    r4, rcov4, _, _ = sb.observed({"settings": raw["controls"]}, refs, response, npz["response"], design["bootstrap"]["score_seed"] + 1)
    e = [4 * i + j for i in range(len(holds)) for j in (0, 1)]
    q = [4 * i + 3 for i in range(len(holds))]
    er = [4 * i + j for i in range(len(refs)) for j in (0, 1)]
    score = {"lane": "PROBE-0003", "agent": "B", "kind": "simulation score", "labels": holds,
             "field_sign_of_label": {lab: hidden["settings"][lab]["field_sign"] for lab in holds},
             "observed": {lab: {"dark": y4[4 * i], "one_recoil": y4[4 * i + 1], "dark_and_one": y4[4 * i + 2], "dark_quadrature": y4[4 * i + 3],
                                "se": np.sqrt(np.diag(cov4)[4 * i:4 * i + 4]).tolist()} for i, lab in enumerate(holds)},
             "forecasts": {}, "targets": tgt}
    mine = None
    for path in a.forecasts:
        doc = json.load(open(path))
        entries = sb.read_forecasts([path], holds)
        for key, entry in entries.items():
            rec = {"registered": region(y4[e], cov4[np.ix_(e, e)], *entry["echo"], tgt["registered_chi2"])}
            if "quadrature" in entry:
                rec["quadrature"] = region(y4[q], cov4[np.ix_(q, q)], *entry["quadrature"], tgt["quadrature_chi2"])
            model = key.split(":", 1)[1]
            if "reference" in doc and model in doc["reference"]:
                ref = doc["reference"][model]
                mean = np.array([ref["settings"][lab][o] for lab in refs for o in ("dark", "one_recoil")])
                rec["reference"] = region(r4[er], rcov4[np.ix_(er, er)], mean, np.array(ref["covariance"]["matrix"]), tgt["reference_chi2"])
            score["forecasts"][key] = rec
        if doc.get("agent") == "B" and "linear_map" in doc:
            mine = doc
    f = score["forecasts"]
    cand, r1, r2, r3 = (f.get("B:" + k) for k in ("candidate", "R1_contact_only", "R2_real_part_dephasing", "R3_sign_blind"))
    if mine is not None:
        clock = {}
        for i, lab in enumerate(holds):
            d0, dr, di = mine["linear_map"][lab]["dark"]
            q0, qr, qi = mine["linear_map"][lab]["dark_quadrature"]
            re, im = np.linalg.solve(np.array([[dr, di], [qr, qi]]), np.array([y4[4 * i] - d0, y4[4 * i + 3] - q0]))
            jac = np.linalg.inv(np.array([[dr, di], [qr, qi]]))
            cov_k = jac @ cov4[np.ix_([4 * i, 4 * i + 3], [4 * i, 4 * i + 3])] @ jac.T
            grad = np.array([-im, re]) / (re * re + im * im)
            forecast = mine["echo_phase_forecast"][lab]
            diff = float(np.angle(np.exp(1j * (np.arctan2(im, re) - forecast))))
            clock[lab] = {"echo_phase_from_ports": float(np.arctan2(im, re)), "overlap_modulus_from_ports": float(np.hypot(re, im)),
                          "rho_times_ramsey_phase": forecast, "difference_wrapped": diff, "port_se_of_phase": float(np.sqrt(grad @ cov_k @ grad))}
        score["two_clocks"] = clock
        score["two_clocks_rms_difference"] = float(np.sqrt(np.mean([c["difference_wrapped"] ** 2 for c in clock.values()])))
    checks = {}
    if cand:
        checks = {
            "C1_candidate_inside_both_regions": bool(cand["registered"]["inside"] and cand["quadrature"]["inside"]),
            "C1_uncertainty_target": bool(max(cand["registered"]["max_combined_se"], cand["quadrature"]["max_combined_se"]) <= tgt["combined_standard_uncertainty_per_marginal"]),
            "C2_contact_only_outside_registered": bool(not r1["registered"]["inside"]),
            "C3_real_part_dephasing_outside_registered": bool(not r2["registered"]["inside"]),
            "C4_sign_blind_outside_quadrature": bool(not r3["quadrature"]["inside"])}
    score["checks"] = checks
    if not cand:
        verdict = "PENDING: Agent B sealed forecast not supplied"
    elif not checks["C1_uncertainty_target"]:
        verdict = "INCONCLUSIVE: combined uncertainty target missed"
    elif not checks["C1_candidate_inside_both_regions"]:
        verdict = "FAIL-FORECAST: Ramsey-calibrated echo forecast outside a 99% region"
    elif not all(checks.values()):
        verdict = "FAIL-DISCRIMINATION: missed " + ", ".join(k for k, v in checks.items() if not v)
    else:
        verdict = "PASS: one calibrated rate ratio carries the Ramsey reading to the echo ports on held-out holds"
    score["verdict"] = verdict
    json.dump(score, open(a.out, "w"), indent=1)
    print(verdict)
    for key, v in f.items():
        print("  %-28s registered %10.2f (%.2f)  quadrature %10.2f (%.2f)%s" % (
            key, v["registered"]["chi2"], v["registered"]["limit"], v.get("quadrature", {}).get("chi2", float("nan")), tgt["quadrature_chi2"],
            "  reference %8.2f (%.2f)" % (v["reference"]["chi2"], v["reference"]["limit"]) if "reference" in v else ""))


if __name__ == "__main__":
    main()
