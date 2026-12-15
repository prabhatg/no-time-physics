from shared import get
from common import intervals
import numpy as np
from scipy.linalg import solve_triangular
def geometry(n):
    p,r=get(4,n,0)
    x=np.rint(p*1e7).astype('int64')
    d=x[:,0]-x[:,0,None]
    assert np.array_equal(r,(d>0)&(d*d>sum((a-a[:,None])**2 for a in x.T[1:])))
    counts=intervals(r)
    return x,r,counts
def inverse(b):
    return solve_triangular(b,np.eye(len(b)),lower=False)
def sorkin(r,c,e):
    from math import comb
    a=np.array([sum(w*comb(n,j)*e**(j+1)*(1-e)**(n-j)
        for j,w in enumerate((1,-9,16,-8)) if n>=j) for n in range(int(c.max())+1)])
    return r*a[c]
def transport(x,r,c):
    p=x/1e7
    C=(c==0)&r
    I=np.eye(len(x))
    W=inverse(I-C)
    for u,v in [(0,1),(1,2)]:
        a,b=p.T[[u,v]]
        H=C*(np.outer(a,b)-np.outer(b,a))/2
        A=W@H@W
        D=W@(H*H)@W+2*A@H@W
        yield A/np.maximum(W,1),D/np.maximum(W,1)
