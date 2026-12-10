"""Score one registered four-vector; observations and both covariance components are supplied separately."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import lsq_linear
from scipy.stats import chi2

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("measurement",type=Path)
p.add_argument("output",type=Path)
args=p.parse_args()
f=json.loads((Path(__file__).parent/"forecast.json").read_text())
obs=json.loads(args.measurement.read_text())
z=np.asarray(obs["central"],float)
vstat,vsyst=(np.asarray(obs[key],float) for key in ("stat_cov","syst_cov"))
assert z.shape==(4,) and all(x.shape==(4,4) and np.allclose(x,x.T) and min(np.linalg.eigvalsh(x))>=-1e-10 for x in (vstat,vsyst))
V=vstat+vsyst
L=np.linalg.cholesky(V)
def distance(res,cov):
    return float(res@np.linalg.solve(cov,res))
limit=float(chi2.ppf(.99,4))
r=z-np.array(f["central"])
zero=distance(z,V)
h=np.array(f["threshold_linear_cov"])
m=np.array(f["mixing_linear_cov"])
bands={}
for label, pairs in f["nonlinear_outer_boxes"].items():
    lo,hi=np.asarray(pairs).T
    fit=lsq_linear(np.linalg.solve(L,np.eye(4)),np.linalg.solve(L,z),bounds=(lo,hi),tol=1e-13)
    assert fit.success
    q=distance(z-fit.x,V)
    bands[label]={"minimum_q":q,"target_region_intersects_outer_box":q<=limit}
out={"observed":z.tolist(),"prediction":f["central"],"residuals":r.tolist(),"chi2_4_99":limit,
     "shared_centers_target_only_q":distance(r,V),"zero_marginal_99_survivors":[i+1 for i,v in enumerate(z) if abs(v)<=2.576*np.sqrt(V[i,i])],"zero_interference_q":zero,"zero_interference_rejected":zero>limit,
     "nonlinear_calibration_sensitivity":bands,"diagonal_marginal_observation_se":np.sqrt(np.diag(V)).tolist(),
     "linear_independent_blocks_q":distance(r,h+m+V),"linear_worst_dependence_upper_cov_q":distance(r,3*(h+m+V))}
args.output.write_text(json.dumps(out,indent=2)+"\n")
