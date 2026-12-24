# B: re-solve A's reduced LP (A's row builder, B's solver) for other empty targets e
import sys; sys.path.insert(0,'.')
# a_hier.py is a copy of campaign/agent-a/studies/LAW-0473/hierarchy.py (PR #1004)
from a_hier import mat
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as F
for e in (0.125,0.25,0.375):
    for n in (1,2,3,4,5,6):
        A,D=mat(n)
        r=linprog(c=D[2].astype(float),A_ub=-A.toarray().astype(float),b_ub=np.zeros(A.shape[0]),
                  A_eq=D[:2].astype(float),b_eq=[1.0,n*e],bounds=[(None,None)]*A.shape[1],method='highs')
        if r.status!=0: print('e',e,'N',n,'status',r.message); continue
        p=2*(1-e)/3-2*r.fun   # flag mean is (1-e)/3; A's 1/2-2*beta is the e=1/4 case
        lam=(4*n*e-1)/(2*n-1)
        constr=lam*2/3+(1-lam)*(1/n+(1-1/n)*2/3) if 0<=lam<=1 else float('nan')
        print(f"e {e} N {n} LP max {p:.10f} construction {constr:.10f} N(p-2/3) {n*(p-2/3):.10f}")
