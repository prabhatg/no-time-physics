"""Independent energy-difference characteristic function, including free-action bias."""
import itertools,json
from pathlib import Path
import numpy as np
from core import rates,write,records
from instrument import ratios
p=json.loads(Path("held.json").read_text())
obs=records("observations.csv")
rows=[]
for r in obs:
    n=int(r["contacts"])
    sign=np.ones(n)
    if r["setting"]=="echo":sign[n//2:]=-1
    gap=dict(zip(("gap_8","gap_13","gap_5"),(ratios()[1],ratios()[2],ratios()[2]-ratios()[1])))[r["reading"]]
    scale=1.12 if r["action"]=="shift12" else 1.
    words=np.array(list(itertools.product((-1,1),repeat=n)))
    k=np.sum(words[:,1:]!=words[:,:-1],axis=1)
    weight=sum(.5*w*rate**k*(1-rate)**(n-1-k) for w,rate in rates(p["q"],p["radius"],r["source"]))
    z=sum(weight*np.exp(-1j*gap*scale*(.13*n+p["theta"]*(words@sign))))
    d=abs(z-complex(float(r["real"]),float(r["imag"])))
    assert d<2e-9
    rows.append((n,r["setting"],r["action"],r["source"],r["reading"],gap,d))
write("controls.csv",["contacts","setting","action","source","reading","calorimeter_gap_ratio","characteristic_function_error"],rows)
