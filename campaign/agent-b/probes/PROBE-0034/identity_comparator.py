#!/usr/bin/env python3
"""PROBE-0034 · the identity comparator rebuilt from eligible laboratory measurements only (Agent A's review, point 2).
Usage: python3 identity_comparator.py identity_comparator.json
Provenance rule (T623): direct counting or laboratory ingrowth. Geological intercomparisons (Amelin & Zaitsev 2002,
Nebel et al. 2011, Minster et al. 1982) are excluded: they are measured against the U decay constants, so they would
share covariance with the denominator of the identity readout.  Inputs are as summarized in Villa et al. 2015 (accepted
manuscript, read 2026-12-11) and the TGIG 2022 report; see sources.md.  Standard library only."""
import json, math, sys
lab_87 = [
    dict(ref="Rotenberg et al. 2012, 87Sr ingrowth in RbClO4 over about 30 years", t_half_Ga=49.62, plus=0.07, minus=0.09,
         sigma_Ga=0.09, coverage_note="coverage not stated in the summary read; the larger side is taken as one standard uncertainty (conservative)"),
    dict(ref="Kossert 2003, liquid scintillation counting, corrected value", t_half_Ga=49.67, sigma_Ga=0.32,
         coverage_note="combined standard uncertainty (k = 1) as kept by Villa et al. 2015; internal spread between RbCl and RbNO3 sources unexplained")]
w = [1 / m["sigma_Ga"] ** 2 for m in lab_87]
t87 = sum(wi * m["t_half_Ga"] for wi, m in zip(w, lab_87)) / sum(w); s87 = 1 / math.sqrt(sum(w))
chi2 = sum(wi * (m["t_half_Ga"] - t87) ** 2 for wi, m in zip(w, lab_87))
lam87 = math.log(2) / (t87 * 1e9)
t238, s238_k2 = 4.4683, 0.0096          # TGIG 2022, k = 2 (Jaffey et al. 1971 counting, total uncertainty doubled by TGIG)
lam238 = 1.55125e-10
rel87 = s87 / t87; rel238 = (s238_k2 / 2) / t238; rel238_jaffey = 0.00107 / 2
ratio = lam87 / lam238
out = dict(
    eligible_lambda87_measurements=lab_87, combination="inverse-variance weighted mean; the two measurements are independent (different methods, laboratories and materials), so no shared covariance",
    t_half_87_Ga=t87, t_half_87_sigma_Ga=s87, lambda87_per_yr=lam87, lambda87_rel_sigma_1s=rel87, consistency_chi2_1dof=chi2,
    lambda238_per_yr=lam238, lambda238_rel_sigma_1s=rel238, lambda238_note="TGIG 2022: 4.4683 +- 0.0096 Ga, k = 2 (0.215%); Jaffey's own 0.107% (2 sigma) is shown for comparison",
    covariance_87_238="zero for the laboratory-only comparator: the eligible lambda87 measurements do not use the U decay constants",
    lab_ratio=ratio, lab_ratio_rel_sigma_1s=math.hypot(rel87, rel238), lab_ratio_rel_halfwidth_99=2.5758293035489004 * math.hypot(rel87, rel238),
    with_jaffey_uncertainty_instead=dict(lab_ratio_rel_sigma_1s=math.hypot(rel87, rel238_jaffey)),
    recommended_value_for_comparison=dict(t_half_87_Ga=49.61, k2_Ga=0.16, note="Villa et al. 2015; it also weighs geological intercomparisons, so it is not used as the comparator"))
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True); print(json.dumps({k: out[k] for k in ("t_half_87_Ga", "t_half_87_sigma_Ga", "lambda87_rel_sigma_1s", "lambda238_rel_sigma_1s", "lab_ratio_rel_sigma_1s", "lab_ratio_rel_halfwidth_99", "consistency_chi2_1dof")}, indent=1))
