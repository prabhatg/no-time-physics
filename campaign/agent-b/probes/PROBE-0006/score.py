"""Agent B · PROBE-0006 · evaluator for the transfer of the action quantum between two recoil measurements
and the electron magnetic moment.

Usage: python3 score.py inputs/source-values.json OUT.json

Arithmetic is decimal with 50 significant digits, so the output is identical on every Python 3.

Per species X the measured h/m(X) times the relative atomic mass A_r(X) is h/m_u.  The electron route gives
h/m_u = alpha^2 c A_r(e) / (2 R_inf).  Uncertainties are propagated to first order and treated as
independent between the recoil measurements, the two atomic masses and the electron route.
  audit      alpha^-1 recomputed from each tabulated h/m, masses and R_inf must equal the paper's published
             value within one unit of its last printed digit plus the rounding of the tabulated inputs
  forecast   h/m(87Rb) predicted from caesium, Q_Cs / A_r(Rb), against the 2020 measurement
  joint      chi-square of the three h/m_u values about their weighted mean, two degrees of freedom
  pairwise   standardised differences of each pair
Thresholds (frozen): two-sided 99 % for one coordinate, 2.5758293035489; 99 % for two degrees of freedom,
-2 ln 0.01 = 9.210340371976184.
"""
import json
import sys
from decimal import Decimal as D, getcontext

getcontext().prec = 50
Z99 = D("2.5758293035489")
CHI2_2_99 = D("9.210340371976184")


def main(inputs_path, out_path):
    src = json.load(open(inputs_path))["values"]
    v = {k: D(e["value"]) for k, e in src.items()}
    u = {k: D(e["uncertainty"]) for k, e in src.items()}
    rel = {k: (u[k] / v[k] if v[k] != 0 else D(0)) for k in v}

    def quad(*xs):
        return sum(x * x for x in xs).sqrt()

    q = {"Rb87": v["h_over_m_Rb87"] * v["Ar_Rb87"], "Cs133": v["h_over_m_Cs133"] * v["Ar_Cs133"],
         "electron": v["c"] * v["Ar_e"] / (2 * v["R_infinity"]) / v["alpha_inverse_from_a_e"] ** 2}
    qrel = {"Rb87": quad(rel["h_over_m_Rb87"], rel["Ar_Rb87"]), "Cs133": quad(rel["h_over_m_Cs133"], rel["Ar_Cs133"]),
            "electron": quad(2 * rel["alpha_inverse_from_a_e"], rel["Ar_e"], rel["R_infinity"])}
    qse = {k: q[k] * qrel[k] for k in q}

    # extraction audit: alpha^-1 from each recoil measurement
    audit = {}
    for name, hm, ar, pub in (("Rb87", "h_over_m_Rb87", "Ar_Rb87", "alpha_inverse_published_Rb"), ("Cs133", "h_over_m_Cs133", "Ar_Cs133", "alpha_inverse_published_Cs")):
        alpha2 = 2 * v["R_infinity"] / v["c"] * v[ar] / v["Ar_e"] * v[hm]
        inv = 1 / alpha2.sqrt()
        se = inv * quad(rel[hm], rel[ar], rel["Ar_e"], rel["R_infinity"]) / 2
        last_digit = D(1).scaleb(v[pub].as_tuple().exponent)
        audit[name] = {"alpha_inverse_recomputed": inv, "alpha_inverse_published": v[pub], "difference": inv - v[pub], "recomputed_standard_uncertainty": se,
                       "published_standard_uncertainty": u[pub], "tolerance": 2 * last_digit, "pass": abs(inv - v[pub]) <= 2 * last_digit}
    audit_ok = all(a["pass"] for a in audit.values())

    # historical-order forecast: caesium 2018 predicts rubidium 2020
    pred = q["Cs133"] / v["Ar_Rb87"]
    pred_se = pred * quad(qrel["Cs133"], rel["Ar_Rb87"])
    z_forecast = (v["h_over_m_Rb87"] - pred) / quad(pred_se, u["h_over_m_Rb87"])
    forecast = {"h_over_m_Rb87_predicted_from_Cs": pred, "prediction_standard_uncertainty": pred_se, "h_over_m_Rb87_measured": v["h_over_m_Rb87"],
                "measured_standard_uncertainty": u["h_over_m_Rb87"], "measured_minus_predicted_relative": (v["h_over_m_Rb87"] - pred) / pred, "z": z_forecast,
                "inside_99": abs(z_forecast) <= Z99}

    def joint(factor):
        w = {k: 1 / (qse[k] * factor) ** 2 for k in q}
        mean = sum(w[k] * q[k] for k in q) / sum(w.values())
        chi2 = sum(w[k] * (q[k] - mean) ** 2 for k in q)
        return mean, 1 / sum(w.values()).sqrt(), chi2

    mean, mean_se, chi2 = joint(D(1))
    f = v["codata_expansion_factor"]
    _, _, chi2_expanded = joint(f)
    pairs = {}
    for a, b in (("Rb87", "Cs133"), ("Rb87", "electron"), ("Cs133", "electron")):
        diff_rel = q[a] / q[b] - 1
        z = (q[a] - q[b]) / quad(qse[a], qse[b])
        pairs["%s_vs_%s" % (a, b)] = {"ratio_minus_one": diff_rel, "relative_standard_uncertainty": quad(qrel[a], qrel[b]), "z": z, "inside_99": abs(z) <= Z99,
                                      "z_with_expansion_factor": z / f}
    checks = {"A_extraction_audit": audit_ok, "F_rubidium_forecast_from_caesium_inside_99": forecast["inside_99"], "J_three_routes_joint_inside_99": chi2 <= CHI2_2_99,
              "P_every_pair_inside_99": all(p["inside_99"] for p in pairs.values())}
    verdict = ("INCONCLUSIVE: the extraction audit failed" if not audit_ok else
               "PASS: one action quantum carries across the three routes at the stated uncertainties" if all(checks.values()) else
               "FAIL-TRANSFER: the three published routes to h/m_u do not agree at their stated uncertainties")
    out = {"lane": "PROBE-0006", "agent": "B", "kind": "retrospective measurement comparison; published laboratory values; outcome publicly known before the freeze",
           "h_over_m_u": {k: {"value": q[k], "standard_uncertainty": qse[k], "relative_standard_uncertainty": qrel[k]} for k in q},
           "audit": audit, "forecast": forecast,
           "joint": {"weighted_mean": mean, "weighted_mean_standard_uncertainty": mean_se, "chi2": chi2, "degrees_of_freedom": 2, "limit_99": CHI2_2_99, "inside_99": chi2 <= CHI2_2_99,
                     "chi2_with_expansion_factor": chi2_expanded, "expansion_factor": f, "inside_99_with_expansion_factor": chi2_expanded <= CHI2_2_99},
           "pairs": pairs, "thresholds": {"z_99_two_sided": Z99, "chi2_2_99": CHI2_2_99}, "checks": checks, "verdict": verdict}

    def clean(x):
        if isinstance(x, dict):
            return {k: clean(y) for k, y in x.items()}
        if isinstance(x, D):
            return format(x.normalize() if x == x.to_integral_value() else +x, ".18E") if x != 0 else "0"
        return x

    json.dump(clean(out), open(out_path, "w"), indent=1)
    print(verdict)
    for k in q:
        print("  h/m_u via %-8s %s  (relative %.2e)" % (k, format(q[k], ".13E"), float(qrel[k])))
    for k, a in audit.items():
        print("  audit %s: recomputed alpha^-1 %s, published %s, difference %.1e" % (k, format(a["alpha_inverse_recomputed"], ".12f"), a["alpha_inverse_published"], float(a["difference"])))
    print("  forecast of h/m(87Rb) from caesium: z = %.2f, measured - predicted = %.3e relative" % (float(z_forecast), float(forecast["measured_minus_predicted_relative"])))
    print("  joint chi2 = %.2f (limit 9.21); with expansion factor %s: %.2f" % (float(chi2), f, float(chi2_expanded)))
    for k, p in pairs.items():
        print("  %s: ratio - 1 = %.3e +/- %.2e, z = %.2f" % (k, float(p["ratio_minus_one"]), float(p["relative_standard_uncertainty"]), float(p["z"])))
    print("  checks:", checks)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
