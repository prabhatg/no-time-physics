# B: check A's LAW-0474 envelope with A's LAW-0473 row builder and B's LP solve
import sys; sys.path.insert(0,'.')
from a_hier import mat   # copy of campaign/agent-a/studies/LAW-0473/hierarchy.py
import numpy as np
from scipy.optimize import linprog
def env(N,e): return min(2*(1+2*e)/3, 2/3+2*(1-2*e)/(3*(2*N-1)), 4*(1-e)/3)
worst=0
for N in (1,2,3,4,5,6):
    A,D=mat(N); Ad=A.toarray().astype(float)
    for e in (0,1/32,1/16,0.1,1/8,0.2,1/4,1/3,3/8,0.45,1/2):
        r=linprog(c=D[2].astype(float),A_ub=-Ad,b_ub=np.zeros(A.shape[0]),A_eq=D[:2].astype(float),
                  b_eq=[1.0,N*e],bounds=[(None,None)]*A.shape[1],method='highs')
        p=2*(1-e)/3-2*r.fun
        worst=max(worst,abs(p-env(N,e)))
        if e==1/16 or (N==6 and e in (0,1/4,1/2)): print(f"N {N} e {e:.4f} LP {p:.10f} envelope {env(N,e):.10f}")
print("max |LP-envelope| over grid:",worst)
print("79/108 =",79/108)
