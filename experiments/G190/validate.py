"""Propagate two unnormalized flavour branches using the instrument's analytic two-state unitary."""
import itertools,json
from pathlib import Path
import numpy as np
from core import rates,write,records
p=json.loads(Path("held.json").read_text())
observed={(int(r["contacts"]),r["setting"],r["source"],r["reading"]):float(r["real"]) for r in records("observations.csv")}
rows=[]
for n,setting in sorted({k[:2] for k in observed}):
    delta=1.25 if setting=="lower-energy" else .67
    x=delta*np.sin(.92)
    gates={}
    for s in (-1,1):
        z=.97+1.36*s*p["theta"]-delta*np.cos(.92)
        h=np.array([[z,x],[x,-z]])
        om=np.hypot(x,z)
        gates[s]=np.cos(om/2)*np.eye(2)-1j*np.sin(om/2)*h/om
    signs=list(itertools.product((-1,1),repeat=n))
    flips=np.array([sum(a!=b for a,b in zip(w,w[1:])) for w in signs])
    values=[]
    for word in signs:
        state=np.array([1.,0.],complex)
        for s in word[:3]:state=gates[s]@state
        marked=np.sqrt([.71,.18])*state
        blank=np.sqrt([.29,.82])*state
        for s in word[3:]:marked,blank=gates[s]@marked,gates[s]@blank
        values.append([np.vdot(marked,marked).real,abs(marked[1])**2+abs(blank[1])**2,abs(marked[1])**2])
    for law in ("symmetric","skew"):
        w=sum(.5*wt*q**flips*(1-q)**(n-1-flips) for wt,q in rates(p["q"],p["radius"],law))
        exact=w@np.array(values)
        for k,c in zip(("near_mark","far_conversion","joint_mark_conversion"),exact):
            e=abs(c-observed[n,setting,law,k])
            assert e<1e-9
            rows.append((n,setting,law,k,c,e))
write("controls.csv",["contacts","setting","source","reading","independent_branch_reading","error"],rows)
