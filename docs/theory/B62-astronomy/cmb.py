"""Retrospective temperature/redshift transfer with independently published thermometer estimates."""
import math
import csv
from pathlib import Path
import json
v=json.loads(Path('cmb-inputs.json').read_text())
z=v['reference_absorber_z'];t0=v['T0_K'];s0=v['T0_sigma_K']
rows=[]
for name,t,sig in v['thermometers']:
    for beta in (0.,0.10,1.):
        m=(1+z)**(1-beta)
        forecast=t0*m
        rows.append(dict(thermometer=name,beta=beta,predicted_K=forecast,observed_K=t,observed_sigma_K=sig,pull=(forecast-t)/math.hypot(sig,m*s0),
                         beta_from_this_reading=1-math.log(t/t0)/math.log1p(z),
                         beta_linear_sigma=math.hypot(sig/t,s0/t0)/math.log1p(z)))
with open('cmb.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    for r in rows:w.writerow({k:format(v,'.12g') if isinstance(v,float) else v for k,v in r.items()})
