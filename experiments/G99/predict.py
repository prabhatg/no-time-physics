from fractions import Fraction as F
from base import *
from apparatus import MARKERS,PAIRS,raw,completed_ticks,station
out=Path(sys.argv[1]);rows=[]
for event,(t,x) in MARKERS.items():
    u,v=raw("A",t,x);rows.append(dict(event=event,A_u=u,A_v=v))
save(out/"A_only.csv",rows)
std=load(ROOT/"G92_standards.csv")
rates={r["material"]:F(int(r["returned"])-int(r["emitted"]),2) for r in std}
beta,_,_=station("B")
cal=[]
for label,t in enumerate((2,6)):
    arrival=F(t)/(1-beta)
    cal.append(dict(pulse=label,A_emit=completed_ticks("A",F(t))[0],B_hit=completed_ticks("B",arrival)[0]))
save(out/"doppler.csv",cal)
a,b=load(out/"doppler.csv")
lam=F(int(b["B_hit"])-int(a["B_hit"]),int(b["A_emit"])-int(a["A_emit"]))*rates["A"]/rates["B"]
forecast=[]
for row in load(out/"A_only.csv"):
    u=F(row["A_u"])/rates["A"];v=F(row["A_v"])/rates["A"]
    forecast.append(dict(event=row["event"],B_u=u*lam*rates["B"],B_v=v/lam*rates["B"],doppler=lam))
save(out/"forecast.csv",forecast)
