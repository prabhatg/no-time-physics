"""Score both published inverse-alpha values and the secondary direct recoil."""
import csv
import json
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 40
pred = json.loads(Path("predictions.json").read_text())
with Path("targets.csv").open(newline="") as stream:
    targets = list(csv.DictReader(stream))
output = []
for target in targets:
    if target["observable"] == "inverse_alpha":
        p = D(pred["inverse_alpha_prediction_for_each_target"])
        u = D(pred["u_inverse_alpha_prediction"])
    else:
        assert target["observable"] == "h_over_m_Rb"
        p = D(pred["h_over_m_Rb_prediction_m2_per_s"])
        u = D(pred["u_h_over_m_Rb_prediction_m2_per_s"])
    measurement, err = D(target["observed"]), D(target["u_observed"])
    residual = measurement - p
    scale = (err**2 + u**2).sqrt()
    lo, hi = abs(residual)/(err+u), abs(residual)/abs(err-u)
    output.append(dict(label=target["label"],unit=target["unit"],observed=measurement,prediction=p,
        u_observed=err,u_prediction=u,residual=residual,fractional_residual_ppb=residual/p*D('1e9'),
        combined_u_uncorrelated=scale,z_uncorrelated=residual/scale,
        min_abs_z_unknown_corr=lo,max_abs_z_unknown_corr=hi,
        abs_z_exceeds_three_at_all_corr=int(lo>3)))
with Path("scores.csv").open("w",newline="") as stream:
    dest = csv.DictWriter(stream,fieldnames=list(output[0]),lineterminator="\n")
    dest.writeheader()
    for row in output:
        dest.writerow({k:format(v,".15g") if isinstance(v,D) else v for k,v in row.items()})
