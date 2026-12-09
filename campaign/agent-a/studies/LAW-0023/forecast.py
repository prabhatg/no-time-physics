"""Compute four held normalized slope forecasts from threshold and K_S pi pi inputs only."""
import itertools
import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent


def covariance(sd, rho):
    return np.outer(sd, sd) * np.array([[1.0, rho], [rho, 1.0]])


def bounds(k, d, dlo, dhi, xy, xy_sd, q):
    lo, hi = np.radians([d - q * dlo[1], d + q * dhi[1]])
    krange = [max(0, k - q*dlo[0]), min(1, k + q*dhi[0])]
    corners = itertools.product(*zip(xy - q*xy_sd, xy + q*xy_sd))
    vals = []
    for x, y in corners:
        phase = math.atan2(-x, y)
        peaks = [phase + n*math.pi for n in range(math.ceil((lo-phase)/math.pi), math.floor((hi-phase)/math.pi)+1)]
        for t, kv in itertools.product([lo, hi, *peaks], krange):
            vals.append(kv*(y*math.cos(t)-x*math.sin(t)))
    return [min(vals), max(vals)]


def main():
    c = json.loads((ROOT / "calibration.json").read_text())
    a = np.array(c["threshold_centers"]).reshape(4, 2)
    errlo = np.array(c["threshold_error_low"]).reshape(4, 2)
    errhi = np.array(c["threshold_error_high"]).reshape(4, 2)
    r = np.eye(8)
    for i, row in enumerate(c["threshold_corr_upper"]):
        r[i,i+1:] = row
        r[i+1:,i] = row
    width = 0.5*(errlo+errhi).ravel()
    hcov = np.outer(width, width)*r
    xy = np.array(c["mixing_xy_in_per_mille"])
    mcov = sum(covariance(c["mixing_"+s+"_sd"], c["mixing_"+s+"_corr"]) for s in ("stat","syst"))
    x,y = xy
    k,d = a[:,0], np.deg2rad(a[:,1])
    m = y*np.cos(d) - x*np.sin(d)
    h = np.zeros((4,8))
    for i in range(4):
        h[i,2*i] = m[i]
        h[i,2*i+1] = k[i]*(-y*np.sin(d[i])-x*np.cos(d[i]))*np.pi/180
    j = np.column_stack((-k*np.sin(d),k*np.cos(d)))
    bands = {str(q):[bounds(*a[i],errlo[i],errhi[i],xy,np.sqrt(np.diag(mcov)),q) for i in range(4)] for q in (1,2,3)}
    doc = {"unit":"0.001 of dimensionless kappa*yprime", "bin_order":[1,2,3,4], "central":(k*m).tolist(),"dephased":[0.0]*4,
           "threshold_linear_cov":(h@hcov@h.T).tolist(),"mixing_linear_cov":(j@mcov@j.T).tolist(),"nonlinear_outer_boxes":bands}
    (ROOT/"forecast.json").write_text(json.dumps(doc,indent=2)+"\n")


if __name__ == "__main__":
    main()
