"""Agent B · PROBE-0021 · public, frozen scoring rule for matched pairs of holds.

Usage:
  python3 score_pair.py --raw RAW.json --derived DERIVED.json --draws DRAWS.npz --design DESIGN.json \
      --outcomes OUTCOMES.json --hidden HIDDEN.json --out SCORE.json  FORECAST.json [FORECAST.json ...]

Each pair holds two holds of equal Ramsey magnitude.  The evaluator reads from the Ramsey clock which pairs have
opposite field sign (six are registered) and which the same sign (two controls).

Model-free pair statistics, from recorded counts only (no calibration, no forecast):
  f = dark / (bright + dark) in a block, variance f (1 - f) / (bright + dark); D = f(first member) - f(second member).
  For an opposite-sign pair the first member is the one whose Ramsey phase is positive.
  ANY law in which the echo depends on the unsigned Ramsey magnitude alone gives both members one distribution,
  so D = 0 in every block, whatever the law's shape.

Gates (all must hold, else INCONCLUSIVE):
  G0 combined standard uncertainty of the candidate forecast within the registered target
  G1 the Ramsey clock types six pairs opposite and two same, every phase at least five standard errors from zero
  G2 the two Ramsey magnitudes of every pair agree: chi2 over eight pairs within the 99% limit
  G4 both dark fractions (registered and quadrature) of the two same-sign control pairs agree: chi2 over four
     differences within the 99% limit
Reported without threshold: the registered-port differences of the opposite-sign pairs.  They vanish under every
sign-blind law; under the signed law they are small but not exactly zero, because the block's arm-phase offset
mixes a little of the odd quadrature into the registered port.  They are therefore not a gate.
Decision:
  K1 chi2 of the quadrature differences D of the six opposite-sign pairs against zero, 99% limit for six
  K2 the candidate forecast (Ramsey phase times one calibrated ratio, sign kept) inside the registered and the
     quadrature 99% regions of all sixteen holds
  K1 beyond its limit and K2 inside   -> SIGNED
  K1 beyond its limit and K2 outside  -> NOT-SIGN-BLIND, FORECAST-OUTSIDE
  K1 within its limit and K2 outside  -> SIGN-BLIND
  K1 within its limit and K2 inside   -> UNRESOLVED
Two things are graded against the hidden law (HIDDEN.json is read only for this and for the post-reveal illustration):
  the class call, from K1 alone: a signed law needs K1 beyond its limit, a rectified law needs K1 within it;
  the forecast check, K2: inside under the signed law, outside under the rectified one.
The study passes if both are right.  A right class call with a wrong forecast check is reported as such.
"""
import argparse
import json
import numpy as np

import score_base as sb


def fraction(counts_by_switch):
    tot = np.sum(np.asarray(counts_by_switch, dtype=float), axis=0)
    bright, dark = tot[0:3].sum(), tot[3:6].sum()
    f = dark / (bright + dark)
    return f, f * (1 - f) / (bright + dark)


def region(y, cov_y, mean, cov_f, limit):
    resid = y - mean
    total = cov_y + cov_f
    stat = sb.quad(resid, total)
    return {"chi2": stat, "limit": limit, "inside": bool(stat <= limit), "max_combined_se": float(np.sqrt(np.diag(total)).max()),
            "max_abs_residual": float(abs(resid).max())}


def pair_statistics(pairs, lim):
    opp = sorted(p for p, r in pairs.items() if r["kind_read_from_ramsey"] == "opposite")
    same = sorted(p for p, r in pairs.items() if r["kind_read_from_ramsey"] == "same")
    chi = lambda items, f: float(sum(f(pairs[p]) ** 2 for p in items))
    k1 = chi(opp, lambda r: r["quadrature"]["z"])
    g2 = chi(pairs, lambda r: r["magnitude_difference"] / r["magnitude_difference_se"])
    g4 = chi(same, lambda r: r["quadrature"]["z"]) + chi(same, lambda r: r["registered"]["z"])
    reg = chi(opp, lambda r: r["registered"]["z"])
    return {"opposite": opp, "same": same,
            "statistics": {"K1_quadrature_differences_of_opposite_pairs": {"chi2": k1, "dof": len(opp), "limit": lim.get(len(opp))},
                           "G2_ramsey_magnitudes": {"chi2": g2, "dof": len(pairs), "limit": lim[len(pairs)]},
                           "G4_same_sign_controls_both_ports": {"chi2": g4, "dof": 2 * len(same), "limit": lim.get(2 * len(same))},
                           "reported_registered_differences_of_opposite_pairs": {"chi2": reg, "dof": len(opp)}}}


def decide(stats, typed_ok, cand, design):
    """Gates, decision and call from the pair statistics and the candidate's two regions.  Pure function of its inputs."""
    tgt, reg, st = design["targets"], design["pairs"], stats["statistics"]
    opp, same = stats["opposite"], stats["same"]
    k1, g2, g4 = (st[k] for k in ("K1_quadrature_differences_of_opposite_pairs", "G2_ramsey_magnitudes", "G4_same_sign_controls_both_ports"))
    gates = {"G0_uncertainty_target": bool(max(cand["registered"]["max_combined_se"], cand["quadrature"]["max_combined_se"]) <= tgt["combined_standard_uncertainty_per_marginal"]),
             "G1_pair_typing": bool(typed_ok and len(opp) == reg["opposite_sign"] and len(same) == reg["same_sign_controls"]),
             "G2_ramsey_magnitudes_match": bool(g2["chi2"] <= g2["limit"]),
             "G4_same_sign_controls_quiet": bool(len(same) > 0 and g4["chi2"] <= g4["limit"])}
    k1_beyond = bool(len(opp) > 0 and k1["limit"] is not None and k1["chi2"] > k1["limit"])
    k2_inside = bool(cand["registered"]["inside"] and cand["quadrature"]["inside"])
    if not all(gates.values()):
        call, verdict = "INCONCLUSIVE", "INCONCLUSIVE: gate not met: " + ", ".join(k for k, v in gates.items() if not v)
    elif k1_beyond and k2_inside:
        call, verdict = "SIGNED", "SIGNED: matched pairs of opposite field sign differ in the quadrature port, and the signed Ramsey forecast holds"
    elif k1_beyond:
        call, verdict = "NOT-SIGN-BLIND, FORECAST-OUTSIDE", "NOT-SIGN-BLIND, FORECAST-OUTSIDE: matched pairs differ, so no sign-blind law fits; the signed Ramsey forecast is outside a 99% region"
    elif not k2_inside:
        call, verdict = "SIGN-BLIND", "SIGN-BLIND: matched pairs of opposite field sign read alike; the echo follows the magnitude only"
    else:
        call, verdict = "UNRESOLVED", "UNRESOLVED: matched pairs read alike and the signed forecast is also inside"
    return {"gates": gates, "decision": {"K1_differences_beyond_zero": k1_beyond, "K2_candidate_inside_both_regions": k2_inside}, "call": call, "verdict": verdict}


def grade(call, law):
    if call in ("INCONCLUSIVE", "UNRESOLVED"):
        return {"class_call": "none", "forecast_check": "none", "study": "NO-CALL"}
    beyond = call in ("SIGNED", "NOT-SIGN-BLIND, FORECAST-OUTSIDE")
    inside = call == "SIGNED"
    class_ok = beyond == (law == "signed")
    forecast_ok = inside == (law == "signed")
    return {"class_call": "right" if class_ok else "wrong", "forecast_check": "right" if forecast_ok else "wrong",
            "study": "PASS" if class_ok and forecast_ok else ("FAIL-CALL" if not class_ok else "CLASS-RIGHT, FORECAST-WRONG")}


def main():
    ap = argparse.ArgumentParser()
    for flag in ("raw", "derived", "draws", "design", "outcomes", "hidden", "out"):
        ap.add_argument("--" + flag, required=True)
    ap.add_argument("forecasts", nargs="*")
    a = ap.parse_args()
    raw, derived, design = (json.load(open(p)) for p in (a.raw, a.derived, a.design))
    outcomes, hidden = json.load(open(a.outcomes)), json.load(open(a.hidden))
    npz = np.load(a.draws)
    names = [str(n) for n in npz["names"]]
    tgt = design["targets"]
    lim = {int(k): v for k, v in tgt["chi2_by_dof"].items()}
    holds = sorted(raw["settings"])
    point, se = derived["point"], derived["standard_error"]

    # --- pair typing and the model-free statistics
    pairs, typed_ok = {}, True
    for name, members in sorted(raw["pairs"].items()):
        ph = [point[m + ":ramsey_phase"] for m in members]
        typed_ok &= all(abs(point[m + ":ramsey_phase"]) >= 5 * se[m + ":ramsey_phase"] for m in members)
        kind = "opposite" if ph[0] * ph[1] < 0 else "same"
        first, second = (members if ph[0] > 0 or kind == "same" else members[::-1])
        ia, ib = names.index(first + ":ramsey_phase"), names.index(second + ":ramsey_phase")
        dmag = abs(point[first + ":ramsey_phase"]) - abs(point[second + ":ramsey_phase"])
        dmag_se = float(np.std(abs(npz["draws"][:, ia]) - abs(npz["draws"][:, ib]), ddof=1))
        rec = {"members": [first, second], "kind_read_from_ramsey": kind, "ramsey_phase": [point[first + ":ramsey_phase"], point[second + ":ramsey_phase"]],
               "magnitude_difference": dmag, "magnitude_difference_se": dmag_se}
        for block, key in (("registered", "holdout_counts_by_switch"), ("quadrature", "quadrature_counts_by_switch")):
            fa, va = fraction(outcomes["settings"][first][key])
            fb, vb = fraction(outcomes["settings"][second][key])
            rec[block] = {"dark_fraction": [fa, fb], "difference": fa - fb, "se": float(np.sqrt(va + vb)), "z": float((fa - fb) / np.sqrt(va + vb))}
        pairs[name] = rec
    stats = pair_statistics(pairs, lim)

    # --- the candidate forecast on all sixteen holds (the PROBE-0003 estimator)
    response = np.array(derived["response_matrix_recorded_by_latent"])
    y4, cov4, _, _ = sb.observed(outcomes, holds, response, npz["response"], design["bootstrap"]["score_seed"])
    e = [4 * i + j for i in range(len(holds)) for j in (0, 1)]
    q = [4 * i + 3 for i in range(len(holds))]
    forecasts = {}
    for path in a.forecasts:
        for key, entry in sb.read_forecasts([path], holds).items():
            rec = {"registered": region(y4[e], cov4[np.ix_(e, e)], *entry["echo"], tgt["registered_chi2"])}
            if "quadrature" in entry:
                rec["quadrature"] = region(y4[q], cov4[np.ix_(q, q)], *entry["quadrature"], tgt["quadrature_chi2"])
            forecasts[key] = rec
    cand = forecasts.get("B:candidate")

    score = {"lane": "PROBE-0021", "agent": "B", "kind": "simulation score", "labels": holds, "pairs": pairs, "typing_reliable": bool(typed_ok),
             "opposite_pairs": stats["opposite"], "same_pairs": stats["same"], "forecasts": forecasts, "targets": tgt, "statistics": stats["statistics"]}
    if cand is None:
        score["verdict"] = "PENDING: Agent B sealed forecast not supplied"
    else:
        score.update(decide(stats, typed_ok, cand, design))
        law = hidden["truth"]["hold"]["law"]
        score["graded_against_hidden_law"] = dict(hidden_law=law, **grade(score["call"], law))
        # post-reveal illustration: the holds a one-hold-per-magnitude schedule would have issued under the hidden mimic rule
        if law == "rectified":
            keep = [i for i, lab in enumerate(holds) if abs(hidden["settings"][lab]["echo_drive"] - hidden["settings"][lab]["ramsey_phase"]) < 1e-12]
            mean, cov = sb.read_forecasts([a.forecasts[0]], holds)["B:candidate"]["quadrature"]
            qq = [4 * i + 3 for i in keep]
            sub = sb.quad(y4[qq] - mean[keep], cov4[np.ix_(qq, qq)] + cov[np.ix_(keep, keep)])
            score["post_reveal_illustration"] = {"what": "candidate quadrature statistic on the holds whose field sign the rectified law copies: what a schedule with one hold per magnitude could have seen",
                                                 "holds": [holds[i] for i in keep], "chi2": sub, "dof": len(keep), "limit": lim.get(len(keep))}
    json.dump(score, open(a.out, "w"), indent=1)
    print(score["verdict"])
    st = score["statistics"]
    print("  " + " | ".join("%s %.2f (%s dof, limit %s)" % (k.split("_")[0], v["chi2"], v["dof"], ("%.2f" % v["limit"]) if v.get("limit") else "none") for k, v in st.items()))
    for key, v in forecasts.items():
        print("  %-28s registered %10.2f (%.2f)  quadrature %10.2f (%.2f)" % (key, v["registered"]["chi2"], v["registered"]["limit"], v.get("quadrature", {}).get("chi2", float("nan")), tgt["quadrature_chi2"]))


if __name__ == "__main__":
    main()
