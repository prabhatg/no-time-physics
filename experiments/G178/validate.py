import math
import json
import numpy as np
from core import write_table, through_density
from instrument import CASES
p=json.load(open("held-source.json"))
rows=[]
for n,case in CASES:
    phi=.22 if case=="resonant" else 1.08
    R=np.array([[math.cos(phi),-math.sin(phi)],[math.sin(phi),math.cos(phi)]])
    u=np.linalg.matrix_power(R,n)@np.array([.25,.12])
    coeff=np.stack([np.linalg.matrix_power(R,n-i)@np.array([0,p["theta_rad"]]) for i in range(n)])
    cov=np.fromfunction(lambda i,j:(1-2*p["q"])**abs(i-j),(n,n))
    expected=np.outer(u,u)+coeff.T@cov@coeff
    actual=through_density(n,p["theta_rad"],p["q"],case)[:2,:2]
    d=float(np.max(np.abs(expected-actual)))
    assert d<1e-11
    rows.append((n,case,d))
write_table("controls.csv",["contacts","setting","autocorrelation_formula_error"],rows)
