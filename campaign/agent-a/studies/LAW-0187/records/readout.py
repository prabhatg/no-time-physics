"""Neutral dipole contractions on the enlarged gauge algebra."""
from math import factorial
from itertools import combinations
import numpy as np

def measure(shape,coarse,X,U,plus,G):
    N=int(np.prod(shape))
    base=np.arange(N)
    unit=np.eye(4,dtype=int)
    shift=lambda d:np.ravel_multi_index(tuple(coarse+d[:,None]),tuple(shape),mode='wrap')
    paths=[]
    for a,b in combinations(range(3),2):
        y=shift(unit[a]+unit[b])
        def line(i,j):
            s=X;t=plus[i,s];r=plus[i,t];p=plus[j,r]
            assert np.array_equal(plus[j,p],X[y])
            return U[i,s]*U[i,t]*U[j,r]*U[j,p]
        paths.append((y,line(a,b),line(b,a)))
    D=G.diagonal().real
    out=[]
    for lag in range(3):
        post=shift(lag*unit[3])
        C=G[post,base]
        det=(1+D/2)*(1+D[post]/2)-abs(C)**2/4
        assert np.all(det>=1-1e-10)
        for q in (1,2):
            M=factorial(q)*(np.e/q)**q*(C/det)**q/det
            vals=[]
            for y,a,b in paths:
                a=a**q;b=b**q
                F=M*M[y].conj()/2
                same=F*(a*a[post].conj()+b*b[post].conj())
                cross=F*(a*b[post].conj()+b*a[post].conj())
                vals.append((same.real.mean(),cross.real.mean()))
            out.extend(np.mean(vals,axis=0))
    out=np.array(out).reshape(3,2,2)
    assert np.all(abs(out[0,:,1])<out[0,:,0]+1e-11)
    assert np.max(out[0,:,0])<=1+1e-11
    return out.ravel()
