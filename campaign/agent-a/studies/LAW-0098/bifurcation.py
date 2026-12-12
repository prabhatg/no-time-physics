"""How much unmodeled quantum stress destroys the selected branch?"""
from contextlib import redirect_stdout
with open('robustness.log','w') as f,redirect_stdout(f):
    from robustness import calc,lattice,grid
from scipy.optimize import root
import numpy as np
from search import L
def correction(p,s,g):
    # periodic massless fermionic determinant per effective real degree
    n=np.arange(0,193)
    a=n[:,None]**2/(L*np.exp(s));b=n[None,:]**2*(L*np.exp(s))
    t=a+b;t[0,0]=1
    q=2*(n>0)+(n==0)
    F=(q[:,None]*q[None,:])*(g*np.exp(4*p)/np.pi**3)/(t**3)
    F[0,0]=0
    v=F.sum()
    return np.array([v,4*v,3*np.sum(F*(a-b)/t)])
def func(q):
    p,s,g=q
    return calc(p,s,grid)+correction(p,s,g)
def test(q,h):
    p,s,g=q
    J=np.array([(func(q+d)[1:]-func(q-d)[1:])/(2*h) for d in h*np.eye(3)[:2]])
    return np.r_[func(q)[1:],np.linalg.det(J)/3000]
for h in [2.e-5,1.e-5]:
    v=root(lambda q:test(q,h),[-.01,-.012,.08],tol=1.e-9)
    print('fold p,s,extra fermion weight',v.x,'error',test(v.x,h))
    assert np.max(abs(test(v.x,h)))<1.e-6
for g in [-1.,0.,.05,.1,1.]:
    q=root(lambda w:func([*w,g])[1:],[0,0])
    F=func([*q.x,g])
    print(g,q.x,F,'stationary within .05',bool(max(abs(F[1:]))<1.e-6 and max(abs(q.x))<.05))
