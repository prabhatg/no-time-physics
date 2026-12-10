"""Independent evaluation of historical Table 2 after the public LAW-0019 forecast freeze.

Analytic Jacobians of the two ordinary least-squares slopes. No import from the
forecast, and the DOWN fit and UP test share only the published table and protocol.
"""
import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np

R_REF = 3.84
COUNT_R_SE = 1.5e-6
GRAD_SE = 8.
T99 = 4.03214298356
MODES = {"signed_height": -1., "equal_sampling": 0., "same_slope": 1.}


def fit(rows):
    R = np.array([float(row["R_n_over_Hg"]) for row in rows])
    B = np.array([float(row["B_Hg_nT"]) for row in rows])
    g = np.array([float(row["g_z_pT_per_cm"]) for row in rows])
    transverse = np.array([float(row["mean_Bt2_nT2"]) for row in rows])
    x = 1000*g/B
    y = 1e6*(R/R_REF-1) - 5e5*transverse/B**2
    ux,vy = x - x.mean(), y - y.mean()
    S = ux @ ux
    slope = float(ux @ vy / S)
    residual = vy - slope*ux
    der_y = ux/S
    der_x = (vy-2*slope*ux)/S
    # Exposure to each coordinate in the publication's native measurement units.
    jac = {"R": der_y*1e6/R_REF,
           "g": der_x*1000/B,
           "B": -der_x*1000*g/B**2 + der_y*1e6*transverse/B**3,
           "T2": -der_y*5e5/B**2,
           "extra_y": der_y}
    return {"run":[r["run"] for r in rows], "x":x, "y":y, "dx":ux, "dy":vy,"B":B,
            "slope":slope,"offset":float(y.mean()-slope*x.mean()),"residual":residual,"jac":jac}


def uncertainty(parts, factors, extra_y_var):
    J={name:[k*f["jac"][name] for f,k in zip(parts,factors)] for name in parts[0]["jac"]}
    sigma_round = {"R":.5e-6/math.sqrt(3),"g":.5/math.sqrt(3),
                   "B":.005/math.sqrt(3),"T2":.05/math.sqrt(3)}
    V = {key:float(sum((block @ block)*sigma_round[key]**2 for block in J[key]))
         for key in sigma_round}
    V["count_R"] = float(sum((b @ b)*COUNT_R_SE**2 for b in J["R"]))
    V["unmodeled_run_scatter"] = float(sum((b @ b)*extra_y_var for b in J["extra_y"]))
    fixed = sum(V.values())
    G=[a*GRAD_SE for a in J["g"]]
    M=[a*sigma for a,sigma in zip(J["T2"],[.7,.5])]
    def sum_sq(blocks):
        return float(sum(a@a for a in blocks))
    def block_sq(blocks):
        return float(sum(a.sum()**2 for a in blocks))
    def shared_sq(blocks):
        return float(sum(a.sum() for a in blocks)**2)
    scenarios = {
      "primary_independent_gradient_map_by_polarity": sum_sq(G)+block_sq(M),
      "independent_gradient_and_map_per_row": sum_sq(G)+sum_sq(M),
      "both_by_polarity": block_sq(G)+block_sq(M),
      "shared_gradient_all_map_by_polarity": shared_sq(G)+block_sq(M),
      "both_shared_across_polarities": shared_sq(G)+shared_sq(M),
      "arbitrary_positive_semidefinite_upper":float(sum(abs(a).sum() for a in G+M)**2),
    }
    return (V, {k:math.sqrt(fixed+val) for k,val in scenarios.items()})


def evaluate(path):
    with path.open() as file:
        rows=list(csv.DictReader(file))
    down=fit([r for r in rows if r["direction"]=="down"])
    up=fit([r for r in rows if r["direction"]=="up"])
    if len(down["run"])!=7 or len(up["run"])!=9: raise ValueError("Wrong number of Table 2 rows")
    d,u=down["slope"],up["slope"]
    dof=len(down["x"])-2
    s2=float(down["residual"]@down["residual"]/dof)
    extra=max(0.,s2-(1e6/R_REF)**2*(COUNT_R_SE**2+(.5e-6)**2/3)-float(np.mean((d*1000*GRAD_SE/down["B"])**2)))
    errors={}
    for model,m in MODES.items():
        e=u-m*d
        terms,scenarios=uncertainty([down,up],[-m,1],extra)
        errors[model]={"transfer_slope_cm":m*d,"residual_cm":e,
          "independent_variance_terms_cm2":terms,
          "scenario":{k:{"se_cm":v,"z":e/v,"accept":abs(e)<=T99*v} for k,v in scenarios.items()}}
    low=up["run"].index("6043"); high=up["run"].index("6042")
    pairs={k:{"forecast_centered_ppm":(m*d*up["dx"]).tolist(),
              "residual_centered_ppm":(up["dy"]-m*d*up["dx"]).tolist(),
              "forecast_high_minus_low_ppm":float(m*d*(up["x"][high]-up["x"][low]))} for k,m in MODES.items()}
    se={}
    for name,factor in [("down",[1.,0.]),("up",[0.,1.])]:
        _,scenarios=uncertainty([down,up],factor,extra)
        se[name]=scenarios
    return {"source":"S. Afach et al., Phys. Lett. B 739 (2014), Table 2; retrospective",
       "n_down":len(down["run"]),"n_up":len(up["run"]),"down_slope_cm":d,"up_slope_cm":u,
       "OLS_slope_uncertainty":se,"down_RSS_per_5_ppm2":s2,"added_run_scatter_var_ppm2":extra,
       "tolerance_multiplier":T99,"comparisons":errors,"up_run_order":up["run"],
       "observed_centered_ppm":up["dy"].tolist(),"observed_high_minus_low_ppm":float(up["y"][high]-up["y"][low]),
       "diagnostic":pairs,
       "interpretation":"An intercept in each polarity is eliminated from the slope and centered contrasts. No independent surveyed neutron/Hg height or published run-by-run covariance is available."}


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--table",type=Path,default=Path("table2.csv"))
    a.add_argument("--out",type=Path,default=Path("up-evaluation.json"))
    opts=a.parse_args()
    opts.out.write_text(json.dumps(evaluate(opts.table),indent=2,allow_nan=False)+"\n")
