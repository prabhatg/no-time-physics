"""Sensitivity supplement after the registered b=0 comparison; no rescore."""
import json
import math
from pathlib import Path
import numpy as np

inputs=json.loads(Path('inputs.json').read_text())['cases']
cov=json.loads(Path('covariance.json').read_text())['candidate_residual_covariance']
pred=json.loads(Path('forecasts.json').read_text())
r=np.array([p['candidate']-c['value'] for p,c in zip(pred, inputs)])
# The whole aSPECT error was reported as a total. Treating it all as systematic
# deliberately overbounds any unknown apparatus cross covariance in this scan.
possible=inputs[0]['sys']*inputs[1]['sys']
series=[]
for rho in [-1.,-.5,0.,.5,1.]:
    v=np.array(cov)
    v[0,1]+=rho*possible
    v[1,0]=v[0,1]
    chisq=float(r@np.linalg.solve(v,r))
    series.append(dict(rho=rho,chi2=chisq,p_2df=math.exp(-chisq/2)))
print(json.dumps(series,indent=2))
