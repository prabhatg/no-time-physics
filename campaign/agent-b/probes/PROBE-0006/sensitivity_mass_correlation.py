"""Agent B · PROBE-0006 · POST-SCORE sensitivity: the correlation between the two tabulated atomic masses.

Usage: python3 sensitivity_mass_correlation.py inputs/source-values.json OUT.json

The frozen scorer took the relative atomic masses of 87Rb and 133Cs as uncorrelated.  CODATA 2022 Table I prints
r(87Rb, 133Cs) = 0.1032.  This script recomputes the forecast statistic and the joint chi-square with that
correlation; nothing else changes.  Decimal arithmetic, 50 digits.  Pointed out by Agent A on issue 42.
"""
import json
import sys
from decimal import Decimal as D, getcontext

getcontext().prec = 50
R = D("0.1032")
src = json.load(open(sys.argv[1]))["values"]
v = {k: D(e["value"]) for k, e in src.items()}
rel = {k: (D(e["uncertainty"]) / D(e["value"]) if D(e["value"]) != 0 else D(0)) for k, e in src.items()}
out = {"kind": "post-score sensitivity, not part of the frozen decision rule", "mass_correlation": str(R), "source": "CODATA 2022 (arXiv:2409.03787) Table I"}
for label, r in (("frozen_uncorrelated", D(0)), ("with_mass_correlation", R)):
    pred = v["h_over_m_Cs133"] * v["Ar_Cs133"] / v["Ar_Rb87"]
    pred_rel2 = rel["h_over_m_Cs133"] ** 2 + rel["Ar_Cs133"] ** 2 + rel["Ar_Rb87"] ** 2 - 2 * r * rel["Ar_Cs133"] * rel["Ar_Rb87"]
    z = (v["h_over_m_Rb87"] - pred) / (pred * pred * pred_rel2 + (v["h_over_m_Rb87"] * rel["h_over_m_Rb87"]) ** 2).sqrt()
    q = [v["h_over_m_Rb87"] * v["Ar_Rb87"], v["h_over_m_Cs133"] * v["Ar_Cs133"], v["c"] * v["Ar_e"] / (2 * v["R_infinity"]) / v["alpha_inverse_from_a_e"] ** 2]
    var = [q[0] ** 2 * (rel["h_over_m_Rb87"] ** 2 + rel["Ar_Rb87"] ** 2), q[1] ** 2 * (rel["h_over_m_Cs133"] ** 2 + rel["Ar_Cs133"] ** 2),
           q[2] ** 2 * (4 * rel["alpha_inverse_from_a_e"] ** 2 + rel["Ar_e"] ** 2 + rel["R_infinity"] ** 2)]
    c01 = q[0] * q[1] * r * rel["Ar_Rb87"] * rel["Ar_Cs133"]
    # generalised chi-square about the best common value: the 2 x 2 block (Rb, Cs) is inverted by hand, the electron is independent
    det = var[0] * var[1] - c01 * c01
    w = [[var[1] / det, -c01 / det, D(0)], [-c01 / det, var[0] / det, D(0)], [D(0), D(0), 1 / var[2]]]
    s = sum(w[i][j] for i in range(3) for j in range(3))
    mean = sum(w[i][j] * q[j] for i in range(3) for j in range(3)) / s
    chi2 = sum((q[i] - mean) * w[i][j] * (q[j] - mean) for i in range(3) for j in range(3))
    out[label] = {"forecast_z": format(z, ".6f"), "measured_minus_predicted_ppb": format((v["h_over_m_Rb87"] / pred - 1) * D("1e9"), ".4f"), "joint_chi2": format(chi2, ".4f")}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
