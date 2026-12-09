"""Agent B · PROBE-0003 · POST-SCORE diagnostic.  Written and run after the single scoring; changes no verdict.

Usage: python3 post_score_residuals.py SCORE.json FORECAST.json OUTCOMES.json OUT.json

The revealed outcome ledger carries the apparatus's own mean latent probabilities for every issued block
(order (+,0), (-,0), (+,1), (-,1); dark = entries 1 + 3, one recoil = entries 2 + 3).  Splitting each residual
into forecast - truth (calibration error carried into the forecast) and observed - truth (counting noise and
unfolding) shows where a residual comes from.  Nothing here was available to any predictor.
"""
import json
import sys
import numpy as np

score, forecast, outcomes = (json.load(open(p)) for p in sys.argv[1:4])
rows, out = [], {"kind": "post-score diagnostic, not part of the frozen decision rule", "settings": {}}
for label in score["labels"]:
    o, f, t = score["observed"][label], forecast["models"]["candidate"]["settings"][label], outcomes["settings"][label]
    reg, quad = np.array(t["latent_mean"]), np.array(t["quadrature_latent_mean"])
    truth = {"dark": reg[1] + reg[3], "one_recoil": reg[2] + reg[3], "dark_quadrature": quad[1] + quad[3]}
    se = dict(zip(("dark", "one_recoil", "dark_quadrature"), (o["se"][0], o["se"][1], o["se"][3])))
    entry = {}
    for key in truth:
        entry[key] = {"apparatus_mean": float(truth[key]), "forecast_minus_apparatus": float(f[key] - truth[key]),
                      "observed_minus_apparatus": float(o[key] - truth[key]), "observed_se": float(se[key])}
    entry["field_sign"] = score["field_sign_of_label"][label]
    out["settings"][label] = entry
    rows.append([entry[k][m] for k in truth for m in ("forecast_minus_apparatus", "observed_minus_apparatus")])
rows = np.array(rows)
names = ("dark", "one_recoil", "dark_quadrature")
out["rms"] = {n: {"forecast_minus_apparatus": float(np.sqrt((rows[:, 2 * i] ** 2).mean())),
                  "observed_minus_apparatus": float(np.sqrt((rows[:, 2 * i + 1] ** 2).mean()))} for i, n in enumerate(names)}
out["sum_squared_z_observed_minus_apparatus"] = {n: float(sum((e[n]["observed_minus_apparatus"] / e[n]["observed_se"]) ** 2 for e in out["settings"].values())) for n in names}
out["number_of_settings"] = len(out["settings"])
json.dump(out, open(sys.argv[4], "w"), indent=1)
print("label sign | quadrature: forecast-truth  observed-truth (z) | dark: forecast-truth  observed-truth (z)")
for label, e in out["settings"].items():
    q, d = e["dark_quadrature"], e["dark"]
    print("%s  %+d  | %+.5f  %+.5f (%+.2f) | %+.5f  %+.5f (%+.2f)" % (label, e["field_sign"], q["forecast_minus_apparatus"], q["observed_minus_apparatus"],
          q["observed_minus_apparatus"] / q["observed_se"], d["forecast_minus_apparatus"], d["observed_minus_apparatus"], d["observed_minus_apparatus"] / d["observed_se"]))
print("rms", json.dumps(out["rms"]))
print("sum of squared z, observed - apparatus mean, %d settings:" % out["number_of_settings"], json.dumps(out["sum_squared_z_observed_minus_apparatus"]))
