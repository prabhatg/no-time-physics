"""Solve the minimum absolute single-edge error on the T430 shared-port grid."""
from fractions import Fraction as F
from itertools import product
from scipy.optimize import linprog
import numpy as np
import json
from pathlib import Path

n,m=3,2
gain=F(1,4)
nodes=list(product(range(n+1),range(m+1)))
edges=[]
for a,b in nodes:
    if a<n: edges.append(((a,b),(a+1,b),0))
    if b<m: edges.append(((a,b),(a,b+1),gain*a))
# Fit arbitrary endpoint offsets, including one redundant additive gauge.
A=[];upper=[]
for u,v,delta in edges:
    signs=np.zeros(len(nodes));signs[nodes.index(v)]=1;signs[nodes.index(u)]=-1
    for sign in [1,-1]:
        A.append([*(sign*signs),-1]);upper.append(float(sign*delta))
objective=[0]*len(nodes)+[1]
sol=linprog(objective,A_ub=A,b_ub=upper,bounds=[(None,None)]*len(nodes)+[(0,None)],method="highs")
assert sol.success
lower=gain*n*m/(2*(n+m))
assert abs(float(lower)-sol.fun)<1e-12
# Supply a primal feasible certificate in rational bins, independent of floating-point residuals.
offsets=[F(float(x)).limit_denominator(10000) for x in sol.x[:-1]]
residuals=[delta-(offsets[nodes.index(v)]-offsets[nodes.index(u)]) for u,v,delta in edges]
assert max(map(abs,residuals))==lower
data={"grid":[n,m],"edge_bound_ticks":str(lower),"same_endpoint_path_gap_ticks":str(gain*n*m),
      "two_path_minimax_ticks":str(gain*n*m/2),"trial":"T430 early-A vs early-B",
      "node_offset_certificate":{f"{a},{b}":str(o) for (a,b),o in zip(nodes,offsets)}}
Path('edge-bound.json').write_text(json.dumps(data,indent=2)+'\n')
