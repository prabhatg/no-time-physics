"""Independent enclosure of T533 return times; no study code is imported."""
import json
from decimal import Decimal as D, localcontext
from pathlib import Path

INTERVALS=32768

def enclose(q,b):
    # f=1/N. Composite midpoint error of the ROUNDTRIP is max|f''|/(12n²).
    n=INTERVALS
    floor=1+min(q,D(0))/4+min(b,D(0))/16
    first=abs(q)+abs(b)
    second=2*abs(q)+10*abs(b)
    curvature=2*first*first/floor**3+second/floor**2
    err=curvature/(12*n*n)+D('1e-38')
    total=D(0)
    for k in range(n):
        u=(D(k)+D('.5'))/n
        h=u*(1-u)
        total+=1/(1+q*h+b*h*(2*u-1)**2)
    value=2*total/n
    return dict(midpoint=str(value),lower=str(value-err),upper=str(value+err))

with localcontext() as ctx:
    ctx.prec=50
    fast=enclose(D('2.4'),D(0))
    slow=enclose(D('-1.8'),D(0))
    flat=enclose(D(0),D(0))
    quartet=enclose(D(0),D(4))
    result=dict(unit_span=True,intervals=INTERVALS,fast=fast,slow=slow,flat=flat,
                same_endpoints_and_midpoint=quartet,
                endpoint_only_lower_bound=str((D(slow['lower'])-D(fast['upper']))/2),
                three_pilot_lower_bound=str((D(flat['lower'])-D(quartet['upper']))/2))
    out=Path(__file__).with_name('check.json')
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
