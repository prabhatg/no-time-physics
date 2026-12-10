"""Exploratory sensitivity of PROBE-0017 to sign choices. Reads the merged inputs."""
from pathlib import Path
import json, csv, sys
from itertools import product
from statistics import NormalDist

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
inputs = root / 'campaign/agent-b/probes/PROBE-0017/inputs'
cal = json.loads((inputs/'calibration.json').read_text())
rows = json.loads((inputs/'readings.json').read_text())['held_out']
pairs = {s['id']:s['pair'] for s in cal['held_out_sources']}
assert len(rows)==len(pairs)==8 and {r['id'] for r in rows}==set(pairs)
unknown = [r['id'] for r in rows if not r['sign_known']]
assert len(unknown)==5
data = []
for signs in product([-1,1],repeat=5):
    sign = dict(zip(unknown,signs))
    obs = [(pairs[r['id']],float(r['d'])*sign.get(r['id'],1),float(r['u'])) for r in rows]
    maxz = max(abs(d/u) for _,d,u in obs)
    fit = []
    for c in ['alpha','q','mu']:
        info = num = 0.
        for (a,b),d,u in obs:
            diff = cal['sensitivities'][a][c]-cal['sensitivities'][b][c]
            num += diff*d/u**2
            info += (diff/u)**2
        fit.append(num/info**.5)
    data.append([*signs,maxz,*fit])
with open('signs.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow([*unknown,'max_abs_z','z_alpha','z_q','z_mu'])
    w.writerows(data)
print('32 assignments, limit',NormalDist().inv_cdf(1-.005/8))
for k,v in zip(['max_abs_z','z_alpha','z_q','z_mu'],list(zip(*data))[5:]):
    print(k,min(v),max(v))
