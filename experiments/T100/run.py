"""Calibrate at n=1,b=2, then vary event fanout and run every update schedule."""
import math
from growth import grow,END
from output import save_table,axes,finish
cal=grow(1,2)
alpha=(cal.depth[END]**2-1)/(len(cal.vertices)-2)
rows=[]
for b in (1,2,3):
    for n in range(1,6):
        keys=[]
        for seed in (101,202,303):
            g=grow(n,b,seed=seed)
            H=g.depth[END]
            N=len(g.vertices)-2
            estimate=math.sqrt(1+alpha*N)
            predicted=2**n
            predicted_N=sum(b*(2*b)**j for j in range(n))
            assert N==predicted_N and H==predicted
            keys.append(g.digest())
            rows.append(dict(branches=b,budget=n,scheduler_seed=seed,interior_events=N,
                             links=len(g.edges),height=H,predicted_N=predicted_N,predicted_H=predicted,
                             alpha=alpha,count_clock=estimate,signed_relative_error=estimate/H-1,
                             graph_sha256=keys[-1]))
        assert len(set(keys))==1
save_table('observations.csv',rows)
assert all(abs(r['signed_relative_error'])<.01 for r in rows if r['branches']==2)
assert all(abs(r['signed_relative_error'])>.10 for r in rows if r['branches']!=2 and r['budget']==5)
fig,ax=axes()
for b in (1,2,3):
    ss=[r for r in rows if r['branches']==b and r['scheduler_seed']==101]
    ax.plot([r['height'] for r in ss],[r['count_clock']/r['height'] for r in ss],'o-',label=f'{b} branch'+('es' if b!=1 else ''))
finish(fig,ax,'One count calibration transfers only within its branch family','Height [elementary links]','Count reading / height')
