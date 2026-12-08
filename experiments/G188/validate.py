"""Pulse energy conservation and a causal, independent delay-line formula for the remote port."""
import json,math
from pathlib import Path
import numpy as np
from core import rates,write,records
from instrument import initial,step,R_LEFT,R_RIGHT
p=json.loads(Path("held.json").read_text())
rows=[]
v=initial()
for t in range(1,14):
    s=1 if t%3 else -1
    u=step(v,s,p["theta"])
    residual=abs(sum(v[:6]**2)+p["theta"]**2-sum(u[:8]**2))
    assert residual<1e-12
    v=u
    rows.append(("energy_tick",t,"fixed-word",residual,0.))
for r in records("observations.csv"):
    if r["reading"]!="transmitted_energy":continue
    n=int(r["contacts"])
    indices=list(range(n-4,-1,-6))
    amps=[p["theta"]*math.sqrt((1-R_LEFT**2)*(1-R_RIGHT**2))*(R_LEFT*R_RIGHT)**i for i in range(len(indices))]
    expected=sum(a*b*sum(w*(1-2*q)**abs(i-j) for w,q in rates(p["q"],p["radius"],r["source"])) for i,a in zip(indices,amps) for j,b in zip(indices,amps))
    residual=abs(float(r["real"])-expected)
    assert residual<1e-9
    rows.append(("far_echo_formula",n,r["source"],residual,expected))
write("controls.csv",["check","contact","source","residual","expected_far_energy"],rows)
