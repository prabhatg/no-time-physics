"""Check j_max=4 against j_max=6 on every held source and length."""
import csv
import json
from core import CASES, SPREAD, through_density, write_table
from instrument import decode, families
with open("held-source.json") as f: p=json.load(f)
rows=[]
for n,case in CASES:
    for family in families(case):
        q=p["q"]
        rules=[(1.,q)] if family=="uniform" else [(.5,q-SPREAD),(.5,q+SPREAD)]
        values=[]
        for cut in ("j4","j6"):
            matrix=sum(w*through_density(n,p["theta_rad"],u,cut) for w,u in rules)
            values.append(decode(matrix,n,cut))
        for k in values[0]:
            rows.append((n,family,k,values[0][k],values[1][k],abs(values[0][k]-values[1][k])))
write_table("cutoff.csv",["contacts","source","reading","jmax4","jmax6","difference"],rows)
