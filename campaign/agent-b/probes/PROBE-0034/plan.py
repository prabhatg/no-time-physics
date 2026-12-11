#!/usr/bin/env python3
"""PROBE-0034 · planning calculation (standard library only).  Usage: python3 plan.py settings.json planning.json
Transfer observable per object j: y_j = ln rho_j, rho_j = ln(1+87Sr*/87Rb)_j / ln(1+206Pb*/238U)_j.
Drift rival: ln(lambda87/lambda238) varies linearly in look-back time tau with slope kappa per Gyr. An object closed at
age T integrates the ratio over [0, T], so to first order y_j = y0 + kappa * T_j / 2.  kappa is fitted by weighted least
squares over the objects; y0 is free (it carries every calibration common to the objects, which therefore cancels).
Residence rival: zircon crystallises tau_r before the Rb-Sr minerals close; the U-Pb logarithm is then lambda238 (T_j + tau_r),
so y_j is low by log1p(tau_r / T_j) exactly.  Its apparent kappa is computed by fitting the same line to that bias.
Closure projection: if each object's closure offset may lie anywhere in +-M (the registered pair margin), the largest
apparent kappa is M * sum_j |c_j|, with c_j the weights of the slope estimator.  Ages enter as registered nominal values."""
import json, math, sys
S = json.load(open(sys.argv[1])); z = S["z99"]; su = S["per_object_u_pb_relative_sigma"]
def fit(T, sig, ys=None):
    x = [t / 2 for t in T]; w = [1 / s ** 2 for s in sig]; W = sum(w); xb = sum(wi * xi for wi, xi in zip(w, x)) / W
    Sxx = sum(wi * (xi - xb) ** 2 for wi, xi in zip(w, x)); out = dict(sigma_kappa_per_Gyr=1 / math.sqrt(Sxx))
    if ys is not None: yb = sum(wi * yi for wi, yi in zip(w, ys)) / W; out["kappa_per_Gyr"] = sum(wi * (xi - xb) * (yi - yb) for wi, xi, yi in zip(w, x, ys)) / Sxx
    return out
def plan(T):
  cases = {}
  for name, sr in S["per_object_rb_sr_relative_sigma_cases"].items():
      so = math.sqrt(sr ** 2 + su ** 2); sig = [so] * len(T); f = fit(T, sig)
      pair = math.sqrt(2) * so
      res = {}
      for tr in S["zircon_residence_kyr_cases"]:
          bias = [-math.log1p((tr * 1e-6) / t) for t in T]; fb = fit(T, sig, bias)
          res[str(tr)] = dict(apparent_kappa_per_Gyr=fb["kappa_per_Gyr"], in_sigma=fb["kappa_per_Gyr"] / f["sigma_kappa_per_Gyr"], bias_of_youngest_object=bias[0])
      x = [t / 2 for t in T]; xb = sum(x) / len(x); sxx = sum((xi - xb) ** 2 for xi in x); cw = [(xi - xb) / sxx for xi in x]
      M = S["registered_margins"]["maximum_same_age_pair_offset"]; m = S["registered_margins"]["meaningful_drift_margin_per_Gyr"]
      decides = z * f["sigma_kappa_per_Gyr"] < m
      need = 0.5 * m / sum(abs(w) for w in cw)
      cases[name] = dict(closure_projection_max_apparent_kappa_per_Gyr=M * sum(abs(w) for w in cw), closure_bound_per_object_for_half_the_margin=need,
                         that_bound_in_Myr_per_object=[need * t * 1e3 for t in T], can_support_constancy_inside_margin=decides,
                         same_age_pair_99_interval_fits_inside_margin=z * pair < M,per_object_sigma=so, sigma_kappa_per_Gyr=f["sigma_kappa_per_Gyr"], kappa_bound_99_per_Gyr=z * f["sigma_kappa_per_Gyr"],
                         oldest_minus_youngest_contrast_sigma=math.sqrt(2) * so, same_age_pair_contrast_limit_99=z * pair, residence=res)
  return dict(cases=cases, objects_for_a_bound_of_0p001_per_Gyr={name: math.ceil((z * cc["sigma_kappa_per_Gyr"] / 1e-3) ** 2 * len(T)) for name, cc in cases.items()})
L = S["lab_ratio"]; ident = math.sqrt(L["lambda87_rel_sigma_1s"] ** 2 + L["lambda238_rel_sigma_1s"] ** 2)
out = dict(note="planning values, not measurements", object_sets={k: dict(objects_Gyr=T, **plan(T)) for k, T in S["object_sets_Gyr"].items()},
           identity_readout=dict(lab_ratio=L["lambda87_per_yr"] / L["lambda238_per_yr"], lab_ratio_rel_sigma=ident,
                                 note="identity compares each rho with the laboratory ratio; it is limited by the laboratory half-lives, not by the objects"))
json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True)
