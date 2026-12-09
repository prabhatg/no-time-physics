"""Evaluate published figure coordinates extracted after the analysis freeze."""
import csv
import json
import math
import sys
from pathlib import Path
import numpy as np
from predict import BASE, CHANNELS, CERT, envelope, hot_from_x, invert, noise_scale, power


def evaluate(rows):
    covariances, evaluated = {}, []
    if {int(r["N"]) for r in rows} != set(CHANNELS) or len(rows) != 4:
        return {"status": "inconclusive: incomplete registered four-channel configuration set",
                "available_measurements": rows}
    for row in sorted(rows, key=lambda r:int(r["N"])):
        n, x, measured = int(row["N"]),float(row["x_mK2"]),float(row["P_fW"])
        if not (120 <= x <= 240 and measured > 0):
            raise ValueError("datum outside frozen window or nonpositive power")
        hot = hot_from_x(x)
        entry = {"N": n, "drawing":row["drawing"], "x_mK2": x, "observed_P_fW":measured,
                 "thermometric_Tomega_mK": hot, "models":{}}
        for model in CERT:
            predicted=power(model,n,hot)
            lo,hi=envelope(model,n,x)
            guard10=envelope(model,n,x,gain_frac=.1)
            entry["models"][model]={"predicted_Tomega_mK_from_Joule_power": invert(model,n,measured),
                                     "predicted_P_fW":predicted,"nominal_residual_fW": measured-predicted,
                                     "sensitivity_envelope_fW":[lo,hi],"compatible":lo<=measured<=hi,
                                     "ten_percent_gain_envelope_fW":guard10,
                                     "compatible_at_ten_percent_gain":guard10[0]<=measured<=guard10[1]}
        evaluated.append(entry)
    for model in CERT:
        gradients=[]
        variances=[]
        for item in evaluated:
            n, delta=item["N"],item["thermometric_Tomega_mK"]-BASE
            def f(t, g, d):
                return power(model,n,t+delta*(1+g)+d,t)
            def derivative(dx, dy, dz, step):
                return (f(BASE+dx*step,dy*step,dz*step)-f(BASE-dx*step,-dy*step,-dz*step))/(2*step)
            gradients.append([derivative(1,0,0,.0001),derivative(0,1,0,.00001)])
            variances.append((derivative(0,0,1,.0001)*noise_scale(n))**2)
        j=np.array(gradients)
        covariance=j @ np.diag([(.01*BASE)**2,.001**2]) @ j.T + np.diag(variances)
        covariances[model]={"order_N":[2,3,4,5],"J_for_shared_base_mK_and_fractional_gain":gradients,
                            "nominal_cov_fW2_assuming_independent_point_noise":covariance.tolist()}
    verdict={m:all(e["models"][m]["compatible"] for e in evaluated) for m in CERT}
    return {"status":"registered retrospective comparison completed","measured":evaluated,
            "satisfies_all_point_envelopes":verdict,"illustrative_covariance":covariances,
            "statistical_limit":"The primary verdict is sensitivity compatibility, not a calibrated p-value."}


if __name__ == "__main__":
    src, dest = map(Path,sys.argv[1:])
    with src.open() as fd:
        rows=list(csv.DictReader(fd))
    dest.write_text(json.dumps(evaluate(rows), indent=2, allow_nan=False)+"\n")
