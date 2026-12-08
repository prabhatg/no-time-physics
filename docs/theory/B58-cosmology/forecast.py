import csv
import json
import math
from itertools import groupby
from pathlib import Path
from common import ARCSEC, DAYS_PER_MPC_ARCSEC2, baseline, table

def calc(d, rows):
    coords = [(float(r["x"]),float(r["y"])) for r in rows]
    b,g=d["b_arcsec"],d["shear"]
    def deflect(x,y):
        r=math.hypot(x,y)
        return b*x/r+g*x, b*y/r-g*y
    mapped=[(x-deflect(x,y)[0],y-deflect(x,y)[1]) for x,y in coords]
    bx,by=(sum(v)/len(v) for v in zip(*mapped))
    fermat, mu = [], []
    for x,y in coords:
        r=math.hypot(x,y)
        fermat.append(((x-bx)**2+(y-by)**2)/2-b*r-g*(x*x-y*y)/2)
        jxx = 1-g-b*y*y/r**3
        jyy = 1+g-b*x*x/r**3
        jxy=b*x*y/r**3
        mu.append(1/abs(jxx*jyy-jxy*jxy))
    return fermat,mu

short=list(csv.DictReader(open("short.csv")))
design=json.loads(Path("design.json").read_text())
predictions, scales=[], []
for (name,world),group in groupby(short,key=lambda r:(r["lens"],r["world"])):
    rows=list(group)
    f,mu=calc(design[name],rows)
    day,ref,flux_a=(float(rows[0][k]) for k in ("delay_DA","flux_ref","flux_A"))
    ref_dl, ref_ddt=baseline(design[name]["zl"],design[name]["zs"])
    for method, sheet in [("relative",1.),("comparison",math.sqrt(mu[0]*ref/flux_a))]:
        ddt=day/(DAYS_PER_MPC_ARCSEC2*sheet*(f[3]-f[0]))
        h=70*ref_ddt/ddt
        dl=ref_dl*70/h
        values={"delay_B":day*(f[1]-f[0])/(f[3]-f[0]),"delay_C":day*(f[2]-f[0])/(f[3]-f[0]),
                **{"flux_"+s:mu[i]/mu[0] for i,s in enumerate("ABCD") if i},"ruler_arcsec":0.010/(dl*ARCSEC),"H0":h}
        scales.append(dict(lens=name,world=world,method=method,sheet=sheet,H0=h,Ddt_Mpc=ddt,Dlens_Mpc=dl))
        predictions.extend(dict(lens=name,world=world,method=method,observable=k,predicted=v) for k,v in values.items())
table("forecasts.csv",predictions)
table("scales.csv",scales)
