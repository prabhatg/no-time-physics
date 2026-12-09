"""Fit calibration quasars and forecast all *object-keyed* held-out medians."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"design.json").read_text())


def rows(path):
    with path.open() as f: return list(csv.DictReader(f))


def features(data):
    """Fixed pivots avoid contamination between train and test in a bootstrap."""
    lam=np.log10([float(r["lambda_rest_angstrom"]) for r in data])-3.4
    lum=np.array([float(r["log10_lbol"]) for r in data])-46.
    z=np.log10(1+np.array([float(r["redshift"]) for r in data]))
    return np.column_stack([np.ones(len(data)),lam,lum,lam*lum]),z


def calibration_weights(data):
    measurement=np.array([(float(r["sigma_lower"])+float(r["sigma_upper"]))/2 for r in data])
    return 1/(D["weight_floor_dex"]**2+measurement**2)


def fit(x,z,y,w,n):
    return np.linalg.lstsq(x*np.sqrt(w)[:,None],(y-n*z)*np.sqrt(w),rcond=None)[0]


def prepare():
    train=rows(BASE/"training.csv")
    held=rows(BASE/"held_covariates.csv")
    x,z=features(train)
    hx,hz=features(held)
    w=calibration_weights(train)
    y=np.array([float(r["log10_tau_days"]) for r in train])
    forecasts={}
    for name,n in D["models"].items():
        beta=fit(x,z,y,w,n)
        forecasts[name]={"exponent":n,"calibrated_beta":beta.tolist(),
          "log10_observer_days":(hx@beta+n*hz).tolist()}
    return {"source":"object-indexed fitted quantiles in 3 bands","keys":[[r["object_id"],r["band"]] for r in held],
            "predictions":forecasts,"training_median_redshift":float(np.median(np.power(10.,z)-1))}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.write_text(json.dumps(prepare(),indent=2,allow_nan=False)+"\n")
