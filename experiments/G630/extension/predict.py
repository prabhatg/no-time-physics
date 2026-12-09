"""Projected-area analytic screen; no ray tracing is used to freeze forecasts."""
import json
import math
from pathlib import Path
D=json.loads(Path("design.json").read_text())
def fraction(lo,hi):
    return max(0,min(hi,4.)-max(lo,1.))/3
rows=[]
for x in D["cases"]:
    d=math.exp(-x["depth"])
    f=x["fraction"]
    k=D["source_comoving_marks"]*f/(2*D["c_marks_per_tick"]*(1-f))*D["theta_radians"]**2*1e6
    scatter=[d,1-d,(1-d)*fraction(1,3/k),(1-d)*fraction(max(2.5,9/k),4),(1-d)*fraction(1,2.5)]
    rows.append(dict(id=x["id"],scatter=scatter,absorb=[d,0,0,0,0],plume_front_microticks=k,plume_back_microticks=4*k))
Path("forecast.json").write_text(json.dumps(rows,indent=2)+'\n')
