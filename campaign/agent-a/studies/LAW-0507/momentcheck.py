"""Independent AP L=52 trace via a 16-site pi-flux cell and Clenshaw evaluation.
No twisted-word arithmetic or imports from the other evaluators.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from math import factorial, prod
from itertools import combinations_with_replacement, groupby
from fractions import Fraction
from functools import reduce
from pathlib import Path
L=52
def grid(n):
    # Reflect individual momenta, then permute axes. At pi flux the reduced
    # zone already has period pi in each axis by the two-site translation.
    rows=list(combinations_with_replacement(range(n),4))
    w=np.array([24//prod(factorial(len(list(g))) for _,g in groupby(row)) for row in rows])
    assert sum(w)==n**4
    k=(2*np.array(rows)+1)*np.pi/L
    return np.cos(k),np.sin(k),w/n**4
def flat():
    c,s,w=grid(L//2)
    h=3-c.sum(axis=1)
    return h*h+(s*s).sum(axis=1),h*w
def flux():
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    eye=np.eye(2)
    gamma=[np.kron(X,eye),np.kron(Y,eye),np.kron(Z,X),np.kron(Z,Y)]
    # Real-space cell shifts at zero momentum, including lower-bit signs.
    T=[reduce(np.kron,[Z]*i+[X]+[eye]*(3-i)) for i in range(4)]
    H=np.array([np.kron(t,np.eye(4)) for t in T])
    J=np.array([np.kron(t,g) for t,g in zip(T,gamma)])
    c,s,w=grid(L//4)
    vals=[]
    for p in np.array_split(np.arange(len(w)),40):
        A=3*np.eye(64)-np.tensordot(c[p],H,axes=1)
        B=A+1j*np.tensordot(s[p],J,axes=1)
        e,V=np.linalg.eigh(B.swapaxes(-1,-2).conj()@B)
        h=((A@V)*V.conj()).sum(axis=1).real
        vals.append(np.array([e,w[p,None]*h/64]))
    return np.concatenate(vals,axis=1).reshape(2,-1)
record=Path('moments.log').read_text().splitlines()
for j,(e,w) in enumerate([flat(),flux()]):
    assert e.min()>=1-1e-10 and e.max()<=49+1e-10
    x=(25-e)/24
    for n in [0,1,4,8,12,16,20,24]:
        ck=.25*.75**np.arange(n+1)
        trace=np.sum(w*np.polynomial.legendre.legval(x,ck))
        expected=float(next(r for r in record if r.startswith(f'flux {j} degree {n} ')).split()[5])
        assert abs(trace-expected)<1e-10
    exact=float(Fraction(next(r for r in record if r.startswith(f'exact {j} ')).split()[2]))
    assert abs(trace-exact)<1e-12
    mean=np.sum(w/np.sqrt(e))
    assert abs(trace-mean)<7*.75**25
    print('L',L,'flux',j,'24th %.12f true %.12f extrema %.8f %.8f'%(trace,mean,min(e),max(e)))
print('All 16 Clenshaw trace comparisons passed')
