"""Exploratory sensitivity to a separately fitted rim contact."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import pi,fsum
from ball import Sector,xi0,best

def cost(group,x,edge):
    parts=[]
    for m in group:
        v=m.v+(6*x-1)/m.R
        v[-1]+=2*edge
        F=m.F
        e,U=eigh_tridiagonal(F*v,m.off,lapack_driver='stev')
        if e[0]<=0:raise ValueError
        w=np.sqrt(e)
        occ=1/np.expm1(np.minimum(2*pi*w,700))
        sx=F*((U*U)@((.5+occ)/w))
        E=m.base+m.trX*(6*x-1)/m.R+2*edge*m.edgeX
        D=pi*(E-fsum(w))-np.log(-np.expm1(-2*pi*w)).sum()-m.entropy
        parts.append(m.multiplicity*np.array([D,pi*6*(m.trX-sx.sum())/m.R,2*pi*(m.edgeX-sx[-1])]))
    return sum(parts)
def solve(n):
    group=[Sector(n,8*n,l) for l in range(n+1)]
    x=np.array([best(group)[0],0.])
    def H(x):
        return np.array([(cost(group,*(x+v))[1:]-cost(group,*(x-v))[1:])/2e-6 for v in 1.e-6*np.eye(2)])
    initial=cost(group,*x)[0]
    for _ in range(12):
        d=cost(group,*x)
        h=H(x)
        if np.linalg.norm(d[1:])<1e-8:break
        step=np.linalg.solve(h,d[1:])
        for k in range(15):
            y=x-step/2**k
            try: dy=cost(group,*y)
            except ValueError:continue
            if np.linalg.norm(dy[1:])<np.linalg.norm(d[1:]):
                x=y
                break
        else:raise ArithmeticError
    assert np.linalg.norm(d[1:])<1e-8 and np.linalg.eigvalsh(h).min()>0
    print(n,'%.7f %.7f %.7f %.7f %.5f'%(*x,d[0],initial-d[0],h[0,1]/np.sqrt(h[0,0]*h[1,1])))
print('n bulk_xi surface_zeta D gain curvature_correlation')
for n in [8,16,32,64]:solve(n)
