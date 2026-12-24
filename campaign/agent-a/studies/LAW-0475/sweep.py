"""Numerical stress test. Uses the LAW-0473 rows, without either 0474 dual."""
from matrix import mat
from math import comb
import numpy as np
from scipy.optimize import linprog
for n in range(2,9):
    A,D,idx=mat(n)
    H=np.zeros((n+1,len(idx)))
    for key,i in idx.items():
        if key[0]==0:H[key[1],i]=D[0,i]
    pair=np.array([z*(z-1)/(n*(n-1)) for z in range(n+1)])@H
    r=n/(2*n-1)
    pred=np.array([(1-r)*comb(n,z)/2**n+r*(.75 if z==0 else .25 if z==1 else 0) for z in range(n+1)])
    def extrema(c,loss):
        rhs=[1,n/4,-(2*n+1)/(12*(2*n-1))+loss/2]
        ans=[]
        for sign in (1,-1):
            sol=linprog(sign*c,A_ub=-A,b_ub=np.zeros(A.shape[0]),A_eq=D,b_eq=rhs,bounds=(None,None),method='highs-ipm',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
            assert sol.success,sol.message
            assert max(abs(D@sol.x-rhs))<1e-7 and min(A@sol.x)>-1e-7
            ans.append(round(sign*sol.fun,10))
        return ans
    for z,c in enumerate(H):
        ab=extrema(c,0)
        assert max(abs(a-pred[z]) for a in ab)<1e-7
    print('N',n,'all',n+1,'histogram bins agree at both extrema within 1e-7')
    p=(1-r)/4
    ab=extrema(pair,.001)
    assert ab[0]>=p-.00075*(n-1)-1e-7 and ab[1]<=p+.003*(4*n-3)/(16*(n-1))+1e-7
    print('loss .001 pair %.7f %.7f tail %.7f %.7f'%(*ab,*extrema(H[-1],.001)),flush=True)
