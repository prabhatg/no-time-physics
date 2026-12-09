import csv
import json
from pathlib import Path
import numpy as np
from scipy.stats import chi2

cfg=json.loads(Path('settings.json').read_text())
f=json.loads(Path('forecasts.json').read_text())
n=cfg['issues']
cases=cfg['cases']
with open('issued.csv') as stream:
    raw=list(csv.DictReader(stream))
vals=[]
miss={}
for case in cases:
    rs=[r for r in raw if r['case']==case]
    assert sum(int(r['issues']) for r in rs)==n
    miss[case]={}
    for arm in ('fundamental','adjoint'):
        vals.append(sum(int(r['issues']) for r in rs if r[arm]=='dark')/n)
        miss[case][arm]=sum(int(r['issues']) for r in rs if r[arm]=='miss')
o=np.array(vals)
with open('matrix-check.csv') as stream:
    matrix=list(csv.DictReader(stream))
twin=[r for r in matrix if r['case'] in ('anticorrelated','persistent','fresh')]
adjerr=max(abs(float(r['local_adjoint_max_error'])) for r in matrix)
def spread(rows,key):
    v=[float(r[key]) for r in rows]
    return max(v)-min(v)
actionerr=max(spread(twin,k) for k in ('left_action','right_action'))
gauge_err=max(spread(group,field) for case in cases
              for a,b in set((r['first'],r['second']) for r in matrix if r['case']==case)
              for group in [[r for r in matrix if r['case']==case and (r['first'],r['second'])==(a,b)]]
              for field in ('fund_ideal_dark','adj_ideal_dark'))
tol=cfg['matrix_tolerance']
control_ok=max(adjerr,actionerr,gauge_err)<tol
out=dict(measured=o.tolist(),missed=miss,local_adjoint_twin_error=adjerr,local_action_twin_range=actionerr,
         gauge_spread=gauge_err,matrix_control_pass=bool(control_ok),df=len(o),
         joint_threshold=float(chi2.ppf(cfg['confidence'],len(o))))
with open('scores.csv','w',newline='') as stream:
    w=csv.writer(stream)
    w.writerow(['case','representation','model','observed_dark_per_issue','forecast','predictive_se'])
    for law in ('memory','fresh'):
        model=f[law]
        means=np.array(model['rows'])[:,[2,4]].ravel()
        cov=np.asarray(model['total_covariance'])
        diff=o-means
        joint=float(diff@np.linalg.solve(cov,diff))
        se=np.sqrt(np.diag(cov))
        good_se=max(se)<=cfg['max_se']
        out[law]=dict(joint_Q=joint,precision_met=bool(good_se),max_se=float(max(se)),local={},
                      verdict='inconclusive' if not (good_se and control_ok) else
                      ('inside' if joint<=out['joint_threshold'] else 'outside'))
        for idx,case in enumerate(cases):
            ii=slice(2*idx,2*idx+2)
            d=diff[ii]
            q=float(d@np.linalg.solve(cov[ii,ii],d))
            out[law]['local'][case]=dict(Q=q,inside99=bool(q<=chi2.ppf(.99,2)))
            for j,r in enumerate(('fundamental','adjoint'),start=2*idx):
                w.writerow([case,r,law,o[j],means[j],se[j]])
Path('score.json').write_text(json.dumps(out,indent=2)+'\n')
