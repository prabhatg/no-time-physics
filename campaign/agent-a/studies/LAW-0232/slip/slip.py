"""Conditional transfer, independent-fluctuation coherence and common-background test."""
from math import exp, log
import numpy as np
from scipy.integrate import solve_ivp
import sympy as S
s,t=13.1779289617,13.4100382829
h=5.4
def uv(q):
    return 1+q/(t-s)*(t/(q+s)+s/(q+t)),s*t/((q+s)*(q+t))
def dyn(q,x):
    u,v=uv(q)
    return (4*u-1)/3+2*x,(4*v-1)/3+2*x
def fmt(*args):return ' '.join(f'{f:.9g}' for f in args)
z=S.symbols('q')
assert S.factor(S.Rational(2,5)/(z*(z+4))-S.Rational(1,10)*(1/z-1/(z+4)))==0
print('q model Sigma mu eta E_G trace_ratio C_lens C_dynamics')
for q,expected,c0 in zip([0,.01,1.,10.],[.40,.40,.52,.83],[None,.038994,.788364,.998773]):
    u,v=uv(q)
    for opt,x in [('base',0),('B',.4/(q+4)),('massive',.1*q/(q+4))]:
        l=(u+h*v)/(1+h)
        a,b=dyn(q,x)
        d=(a+h*b)/(1+h)
        c=u**2/(u**2+h*h*v**2)
        print(q,opt,fmt(l,d,2*l/d-1,.3*l/.8,4*l-3*d,c,a**2/(a**2+h*h*b**2)))
        assert abs((4*l-3*d)-(1-6*x))<1e-10
        if opt=='B':assert abs(4*l-3*d-expected)<.01
        if c0:assert abs(c-c0)<.000001
def evolve(q0,coupling,steps):
    f=1/(1+h)
    def fun(y,x):
        q=q0*exp(-2*y)
        a,b=dyn(q,coupling*q/(q+4))
        M=np.array([[f*a,(1-f)*b],[f*b,(1-f)*a]])
        X,Y=x.reshape(2,2,2)
        return np.r_[Y.ravel(),(1.5*M@X-.5*Y).ravel()]
    sol=solve_ivp(fun,(0,log(2)),np.r_[np.eye(2).ravel(),np.eye(2).ravel()],
                 method='DOP853',rtol=1e-12,atol=1e-14,max_step=log(2)/steps)
    assert sol.success
    X,Y=sol.y[:,-1].reshape(2,2,2)
    u,v=uv(q0/4)
    lens=np.array([f*u,(1-f)*v])@X
    coh=(lens@X[0])**2/((lens@lens)*(X[0]@X[0]))
    return np.array([X[1].sum()/X[0].sum(),Y[0].sum()/X[0].sum(),lens.sum()/Y[0].sum(),coh])
print('q_initial residue delta_H/delta_V f_V E_G coherence')
for q in [0,.01,1,10]:
    for c in [0,.1]:
        a=evolve(q,c,16)
        assert np.max(np.abs(a-evolve(q,c,32)))<1e-10
        if not q:assert np.max(np.abs(a[:3]-1))<1e-10
        print(q,c,fmt(*a))
