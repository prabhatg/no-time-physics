import json,csv
from pathlib import Path
import numpy as np
from scipy.stats import chi2
from apparatus import acquire,LABEL
load=lambda f:json.loads(Path(f).read_text());cases=load('cases.json');cal=load('calibration.json');fc=load('forecasts.json');rows=[];records={}
for k,(x,y) in cases.items():
 a,la=acquire('T470',x,cal);b,lb=acquire('T470',y,cal);delta=np.array(b)-np.array(a);f=fc[k];records[k]=[la,lb]
 for i,sensor in enumerate(LABEL):
  obs=delta[i];pred=f['candidate'][i];rival=f['rival'][i];h=f['half_95'][i]
  rows.append(dict(pair=k,sensor=sensor,reference=a[i],intervention=b[i],difference=obs,forecast=pred,rival=rival,signed_error=pred-obs,rival_error=rival-obs,low95=obs-h,high95=obs+h,contains_zero=abs(obs)<=h))
with Path('scores.csv').open('w',newline='') as out:
 w=csv.DictWriter(out,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
Path('records.json').write_text(json.dumps(records,indent=2,sort_keys=True)+'\n')
lines=['# Fixed-load crossover results','','The effect is intervention minus a fresh reference at identical radius, exchange rate, applied load, stiffness, pressure correction, local hazard-switch time, optical rearming and receiver gate. Only the emitter-port assignment or only the prepared phase frequency changed. The interval is the projected simultaneous 95% band across eight readout channels for that preparation pair.','','| Pair | Designated readout | Measured change [95% interval] | Frozen common-law change |','|---|---|---:|---:|']
for r in rows:
 if (r['pair'].endswith('port-swap') and r['sensor']=='pulse_ratio_A') or (r['pair'].endswith('gap-swap') and r['sensor']=='conditional_X'):
  lines.append(f"| {r['pair']} | {r['sensor']} | {r['difference']:.7f} [{r['low95']:.7f}, {r['high95']:.7f}] | {r['forecast']:.7f} |")
lines+=['','Each of eight pairs issues 480,000 phase attempts plus 480,000 outer-cycle pulse opportunities across its two independent acquisitions. Conditional and unconditional quadratures share detections. Calibration data and common calibration uncertainties carry over from T470; all acquisition seeds are new. The primary source of statistical power in B178 remains its original static redshift comparison.','', '[Full signed score table](scores.csv) · [Branch ledgers](records.json) · [Prospective protocol](protocol.md)']
Path('result.md').write_text('\n'.join(lines)+'\n')
