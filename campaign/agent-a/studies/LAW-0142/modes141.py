"""LAW-0137 threshold evaluated twice, followed by full diagonalization."""
import math,csv
import numpy as np
from scipy.integrate import quad
from scipy.special import k0
from scipy.optimize import brentq
from functools import lru_cache
from math import pi,sqrt
def fourth(t):
    if t<2:
        q=math.exp(-2*pi/t)
        return (64*q/t)/t*sum(q**(n*(n+1)) for n in range(6))**4
    q=math.exp(-pi*t/2)
    return (1+2*sum((-1)**n*q**(n*n) for n in range(1,9)))**4
@lru_cache(None)
def threshold(r):
    f=lambda x:x*math.exp(-x)*fourth(x/r)
    H,err=np.sum([quad(f,a,b,epsabs=3e-14,epsrel=3e-14)
                   for a,b in [(0,2*r),(2*r,np.inf)]],axis=0)
    assert err<1e-11
    return 2+4*H
def winding(r,mult=1):
    n=mult*math.ceil(62**2/(8*pi*r))
    a=np.zeros(n+1)
    for j in range(1,n+1,2):a[j::2*j]+=j
    return 2+512*r*r*np.dot(a[1::2],k0(2*np.sqrt(2*pi*r*np.arange(1,n+1,2))))
def gap(N,F,D,v=1):
    h=D+8*(N-1)*v
    return F-128*N*v*v/(h+math.hypot(h,16*math.sqrt(N)*v))
def direct(N,F,D,v=1):
    diff=np.column_stack((np.ones(N),-np.eye(N)))
    H=8*v*diff.T@diff;H[0,0]+=D
    return D+F+8*N*v-np.linalg.eigvalsh(H)[-1]
def zero(N,gs):
    return brentq(lambda r:gap(N,threshold(r),4*pi*r*r/gs),.001,2,xtol=1e-14)
if __name__=='__main__':
    with open('modes.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['N','gs','r','F','disk','loop_gap','project_R','eigen_gap','winding_error','matrix_error'])
        for N in (1,2,4,16):
            for gs in (.01,.001):
                root=zero(N,gs)
                check=brentq(lambda r:direct(N,winding(r),4*pi*r*r/gs),.005,1,xtol=1e-14)
                assert abs(root-check)<1e-10
                if (N,gs)==(1,.01):assert abs(root-.06139632598)<1e-9
                print('N, gs, zero, check, scaling',N,gs,*['%.12f'%x for x in (root,check,sqrt(gs*(3+4*N)/(6*pi)))])
                for r in (.01,.1,1,4,10):
                    F=threshold(r);D=4*pi*r*r/gs
                    err=max(abs(F-winding(r,m)) for m in (1,2))
                    mismatch=max(abs(gap(N,F,D,v)-direct(N,F,D,v)) for v in (1,.5,.25))
                    assert err<1e-9 and mismatch<1e-8 and abs(gap(N,F,0)-(F-8))<1e-12
                    assert (gap(N,F,D)>0)==(r>root)
                    out.writerow([N,gs,r]+['%.13g'%x for x in (F,D,F-8,F-8+D/(N+1),gap(N,F,D),err,mismatch)])
