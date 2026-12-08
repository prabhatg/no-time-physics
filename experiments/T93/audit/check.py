"""Post-primary audit of bin-resolved errors and end-wall sensitivity."""
from pathlib import Path
import sys
import json
import csv
import numpy as np
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from model import simulate,B,LABELS
case=next(c for c in json.loads((root/'inputs/cases.json').read_text())['cases'] if c['case']=='held')
rows=[]
for half in (72,96):
    measured,bins=simulate(case,half)
    b=np.array(bins)
    for i,(clock,gap) in enumerate(zip(LABELS,(.2,.65,.45))):
        w=b[:,(9 if clock=='pair' else 2)]
        z=b[:,10+2*i]+1j*b[:,11+2*i]
        target=np.exp(-1j*gap*(B*b[:,1]+b[:,8]))
        rows.append((half,clock,w@abs(z-target)/sum(w),measured['full_error_'+clock],measured['excess_error_'+clock],
                     measured['home_yield'],measured['bypass_yield'],measured['edge_max']))
with (root/'audit'/'results.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(('carrier_halfwidth','clock','weighted_absolute_bin_error','averaged_full_error','averaged_excess_error','home','bypass','max_edge'))
    w.writerows([[v if isinstance(v,(int,str)) else format(v,'.14g') for v in row] for row in rows])
assert max(abs(rows[i][j]-rows[i+3][j]) for i in range(3) for j in range(3,7))<1e-5
