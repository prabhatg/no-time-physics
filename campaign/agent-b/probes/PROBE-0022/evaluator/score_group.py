"""Agent B · PROBE-0022 · public, frozen scoring rule for matched compositions of segmented holds.

Usage:
  python3 score_group.py --raw RAW.json --derived DERIVED.json --draws DRAWS.npz --design DESIGN.json \
      --outcomes OUTCOMES.json --hidden HIDDEN.json --out SCORE.json  FORECAST.json [FORECAST.json ...]

Each registered pair holds two streams with the same Ramsey total (design.json, "pairs").  The compositions are public.

Count-only pair statistics (no calibration, no forecast):
  f = dark / (bright + dark) in a block, variance f (1 - f) / (bright + dark); D = f(first member) - f(second member),
  in the registered port and in the quadrature port.  ANY response that depends on the Ramsey total alone gives both
  members of a pair one distribution, so every D is zero whatever the shape of the response.

Gates (all must hold, else INCONCLUSIVE):
  G0 combined standard uncertainty of the candidate forecast within the registered target
  G1 every Ramsey total positive and at least five standard errors from zero
  G2 the two Ramsey totals of every pair agree: chi2 over the nine pairs within the 99.9% limit
  G4 both ports of the two control pairs agree: chi2 over four differences within the 99.9% limit
The gates are set at 99.9% so that together they withhold a call in a few worlds per thousand; a first design at 99%
withheld the call in one of seven rehearsal worlds on a mismatch of totals far too small to move any contrast.
Class call, from counts alone.  K_x = sum of z^2 over the differences of contrast x (two ports per pair: six for
order, four for size, four for count), set against the family-wise 99% limit for three contrasts at that number:
  K_order beyond             -> ORDER-DEPENDENT
  else K_size beyond         -> SIZE-DEPENDENT
  else K_count beyond        -> COUNT-DEPENDENT
  else                       -> GROUPING-INVARIANT, to the registered memory depth of two and the measured resolution
Forecast check, graded separately: the candidate forecast (echo phase = one calibrated ratio times the Ramsey total)
inside the registered and the quadrature 99% regions of all eighteen holds.
Graded against the hidden law (HIDDEN.json is read only for this): the class call against design.json
"expected_call", and the forecast check (inside under additive and winding, outside under the others).  A law outside
the registered depth (memory3) is graded as such.  The grading block also lists, from the hidden file, the true
echo-phase difference of every pair and which pairs the sealed law moved at all, so that the observed contrast and the
generator's class are reported side by side and a law that never bent inside the issued range cannot pass unnoticed.

Reported, in no decision, and calibrated (it uses the predictor's linear map): for each pair the echo-phase
difference Delta between its members read back from both ports, with sin(Delta) (the signed quadrature of a link
between the two groupings), sin^2(Delta/2) (its dark probability) and 1 - cos(Delta) (the work such a link would
cost on the lower exchange state, in units of the exchange energy J of LAW-0035).  This ledger is inferred from the
phase difference; no calorimeter is simulated.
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


def contrast_statistics(pairs, registered, tgt):
    out = {}
    for kind in ("order", "size", "count", "control"):
        names = sorted(p for p, spec in registered.items() if spec["contrast"] == kind)
        chi = float(sum(pairs[p][port]["z"] ** 2 for p in names for port in ("registered", "quadrature")))
        out[kind] = {"pairs": names, "chi2": chi, "dof": 2 * len(names), "limit": tgt["control_chi2"] if kind == "control" else tgt["contrast_chi2_family_of_three_by_dof"][str(2 * len(names))]}
    return out


def decide(con, g1, g2, cand, tgt):
    gates = {"G0_uncertainty_target": bool(max(cand["registered"]["max_combined_se"], cand["quadrature"]["max_combined_se"]) <= tgt["combined_standard_uncertainty_per_marginal"]),
             "G1_ramsey_totals_resolved": bool(g1), "G2_ramsey_totals_match": bool(g2["chi2"] <= g2["limit"]),
             "G4_controls_quiet": bool(con["control"]["chi2"] <= con["control"]["limit"])}
    beyond = {k: bool(con[k]["chi2"] > con[k]["limit"]) for k in ("order", "size", "count")}
    inside = bool(cand["registered"]["inside"] and cand["quadrature"]["inside"])
    if not all(gates.values()):
        call = "INCONCLUSIVE"
    elif beyond["order"]:
        call = "ORDER-DEPENDENT"
    elif beyond["size"]:
        call = "SIZE-DEPENDENT"
    elif beyond["count"]:
        call = "COUNT-DEPENDENT"
    else:
        call = "GROUPING-INVARIANT"
    text = {"INCONCLUSIVE": "a gate was not met", "ORDER-DEPENDENT": "streams made of the same segments read differently in a different order",
            "SIZE-DEPENDENT": "streams of equal total and equal number of segments read differently for different sizes, and order does not matter",
            "COUNT-DEPENDENT": "streams of equal total read differently for a different number of segments, and neither sizes nor order matter",
            "GROUPING-INVARIANT": "no registered regrouping of an equal total moves the reading, to a memory depth of two"}[call]
    verdict = "%s: %s; the additive forecast is %s both regions" % (call, text, "inside" if inside else "outside") if call != "INCONCLUSIVE" else "INCONCLUSIVE: " + text
    return {"gates": gates, "decision": {"contrast_beyond_limit": beyond, "candidate_inside_both_regions": inside}, "call": call, "verdict": verdict}


def grade(call, inside, law, design):
    hl = design["hidden_law"]
    if call == "INCONCLUSIVE":
        return {"class_call": "none", "forecast_check": "none", "study": "NO-CALL"}
    if law in hl["outside_registered_depth"]:
        return {"class_call": "outside the registered depth; call was " + call, "forecast_check": "inside" if inside else "outside", "study": "OUTSIDE-REGISTERED-DEPTH"}
    class_ok = call == hl["expected_call"][law]
    forecast_ok = inside == (hl["expected_call"][law] == "GROUPING-INVARIANT")
    return {"class_call": "right" if class_ok else "wrong", "forecast_check": "right" if forecast_ok else "wrong",
            "study": "PASS" if class_ok and forecast_ok else ("FAIL-CALL" if not class_ok else "CLASS-RIGHT, FORECAST-WRONG")}


def truth_by_pair(hidden, registered):
    """Read only for grading: what the sealed law did to each registered pair, in echo phase."""
    hold, out = hidden["truth"]["hold"], {}
    for name, spec in sorted(registered.items()):
        a, b = (hidden["settings"][m] for m in spec["members"])
        d = hold["rho"] * (a["echo_drive"] - b["echo_drive"])
        wrapped = float(np.angle(np.exp(1j * d)))
        out[name] = {"contrast": spec["contrast"], "true_echo_phase_difference_rad": float(d), "modulo_a_turn_rad": wrapped, "moved": bool(abs(wrapped) > 1e-9)}
    return out


def link_ledger(pairs, holds, y4, cov4, linear_map):
    """Echo phase of each hold read back from (dark, dark_quadrature) through the predictor's linear map; calibrated."""
    theta, var = {}, {}
    for i, lab in enumerate(holds):
        m = linear_map[lab]
        A = np.array([[m["dark"][1], m["dark"][2]], [m["dark_quadrature"][1], m["dark_quadrature"][2]]])
        idx = [4 * i, 4 * i + 3]
        k = np.linalg.solve(A, y4[idx] - np.array([m["dark"][0], m["dark_quadrature"][0]]))
        ck = np.linalg.solve(A, np.linalg.solve(A, cov4[np.ix_(idx, idx)]).T).T
        g = np.array([-k[1], k[0]]) / (k @ k)
        theta[lab], var[lab] = float(np.arctan2(k[1], k[0])), float(g @ ck @ g)
    out = {}
    for name, rec in pairs.items():
        a, b = rec["members"]
        d = float(np.angle(np.exp(1j * (theta[a] - theta[b]))))
        out[name] = {"echo_phase_read_back_rad": [theta[a], theta[b]], "difference_rad": d, "se_rad_counting_only": float(np.sqrt(var[a] + var[b])),
                     "signed_quadrature_sin": float(np.sin(d)), "dark_probability": float(np.sin(d / 2) ** 2), "work_over_J": float(1 - np.cos(d))}
    return out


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
    tgt, registered = design["targets"], design["pairs"]["registered"]
    holds = sorted(raw["settings"])
    point, se = derived["point"], derived["standard_error"]
    assert {p: list(m) for p, m in raw["pairs"].items()} == {p: list(s["members"]) for p, s in registered.items()}, "the issued pairs are not the registered ones"

    pairs, g1, g2chi = {}, True, 0.0
    for name, spec in sorted(registered.items()):
        first, second = spec["members"]
        g1 &= all(point[m + ":ramsey_phase"] >= 5 * se[m + ":ramsey_phase"] for m in spec["members"])
        ia, ib = names.index(first + ":ramsey_phase"), names.index(second + ":ramsey_phase")
        dtot = point[first + ":ramsey_phase"] - point[second + ":ramsey_phase"]
        dtot_se = float(np.std(npz["draws"][:, ia] - npz["draws"][:, ib], ddof=1))
        g2chi += (dtot / dtot_se) ** 2
        rec = {"contrast": spec["contrast"], "members": [first, second], "compositions": spec["compositions"],
               "ramsey_total": [point[first + ":ramsey_phase"], point[second + ":ramsey_phase"]], "total_difference": dtot, "total_difference_se": dtot_se}
        for block, key in (("registered", "holdout_counts_by_switch"), ("quadrature", "quadrature_counts_by_switch")):
            fa, va = fraction(outcomes["settings"][first][key])
            fb, vb = fraction(outcomes["settings"][second][key])
            rec[block] = {"dark_fraction": [fa, fb], "difference": fa - fb, "se": float(np.sqrt(va + vb)), "z": float((fa - fb) / np.sqrt(va + vb))}
        pairs[name] = rec
    con = contrast_statistics(pairs, registered, tgt)
    g2 = {"chi2": float(g2chi), "dof": len(registered), "limit": tgt["ramsey_total_chi2"]}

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
    score = {"lane": "PROBE-0022", "agent": "B", "kind": "simulation score", "labels": holds, "pairs": pairs, "contrasts": con,
             "ramsey_totals": g2, "forecasts": forecasts, "targets": tgt}
    if cand is None:
        score["verdict"] = "PENDING: Agent B sealed forecast not supplied"
    else:
        score.update(decide(con, g1, g2, cand, tgt))
        law = hidden["truth"]["hold"]["law"]
        score["graded_against_hidden_law"] = dict(hidden_law=law, **grade(score["call"], score["decision"]["candidate_inside_both_regions"], law, design))
        truth = truth_by_pair(hidden, registered)
        score["graded_against_hidden_law"]["truth_by_pair"] = truth
        score["graded_against_hidden_law"]["contrasts_the_law_moved"] = sorted({v["contrast"] for v in truth.values() if v["moved"]})
        score["link_ledger_reported_not_decided"] = link_ledger(pairs, holds, y4, cov4, json.load(open(a.forecasts[0]))["linear_map"])
    json.dump(score, open(a.out, "w"), indent=1)
    print(score["verdict"])
    print("  " + " | ".join("K_%s %.2f (limit %.2f)" % (k, v["chi2"], v["limit"]) for k, v in con.items()) + " | G2 %.2f (%.2f)" % (g2["chi2"], g2["limit"]))
    for key, v in forecasts.items():
        print("  %-28s registered %10.2f (%.2f)  quadrature %10.2f (%.2f)" % (key, v["registered"]["chi2"], v["registered"]["limit"], v.get("quadrature", {}).get("chi2", float("nan")), tgt["quadrature_chi2"]))


if __name__ == "__main__":
    main()
