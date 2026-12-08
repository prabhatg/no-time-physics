"""Refine character cutoff and preserve any shifts above 0.001 in the record."""
import json
from pathlib import Path
from core import dp,rates,write
import instrument as ins
p=json.loads(Path("held.json").read_text())
rows=[]
for n,c in ins.CASES:
    for law in ("symmetric","skew"):
        values=[]
        for dim in (6,8):
            v,o=ins.build(n,p["theta"],c,cut=dim)
            rho=sum(w*dp(v,o,q) for w,q in rates(p["q"],p["radius"],law))
            values.append(ins.decode(rho,n,c))
        for key,y in values[0].items():
            shift=abs(y-values[1][key])
            if c=="open" and key in ("right_excited","both_excited"):assert abs(y)<1e-12
            rows.append((n,c,law,key,y,values[1][key],shift,int(shift>.001)))
write("controls.csv",["contacts","setting","source","reading","jmax2p5","jmax3p5","difference","flag_0p001"],rows)
