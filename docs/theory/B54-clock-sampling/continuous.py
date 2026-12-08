"""Adversarial continuous packet arrivals and a clock-gate interpolation bound."""
import json
import numpy as np
from shared import ROOT,save
gain=json.loads((ROOT/'source-meter.json').read_text())['fit']['energy_per_quantum']/.006
rows=[]
for n in (2,4,8,16):
    h=2/n;gates=np.linspace(0,2,n+1);worst=0
    for s in np.linspace(0,2,4097):
        clock=np.maximum(gates-s,0.)
        half=n//2
        estimate=np.trapezoid(clock[half:],gates[half:])-np.trapezoid(clock[:half+1],gates[:half+1])
        exact=1-s*s/2 if s<=1 else (2-s)**2/2
        worst=max(worst,abs(estimate-exact))
    assert abs(worst-h*h/8)<1e-12
    rows.append(dict(intervals=n,step_over_T=h,continuous_max_rad=worst*gain,analytic_bound_rad=h*h*gain/8))
save('continuous-bounds.csv',rows)
