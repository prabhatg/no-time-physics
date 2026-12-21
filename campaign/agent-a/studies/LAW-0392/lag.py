"""Finite, deliberately synchronized counterpropagating records. No simulation time hidden."""
import numpy as np
from math import cosh,acosh,sqrt
from scipy.optimize import brentq
def v2(c):
    return 4*(c-1)**2*((c-1)+(c+1)**2/(3*c))
def check(order,variance,echo=False):
    c=brentq(lambda x:v2(x)-variance,1,2,xtol=1e-15)
    u,w=np.polynomial.legendre.leggauss(order)
    u=np.r_[0,u];w=np.r_[0,w/2]
    e=np.array([c]);prob=np.array([1.])
    budget=2*cosh(4*acosh(c))
    for i in range(2,5):
        trans=w[None,:]/e[:,None]
        trans[:,0]=1-1/e
        if echo and i==3:
            # Reset the pair to rest while the station recovers the energy.
            e=np.ones(len(e))
        else:
            b=e[:,None]*c+np.sqrt((e[:,None]**2-1)*(c*c-1))*u
            b[:,0]=e
            e=b.ravel()
            prob=(prob[:,None]*trans).ravel()
            if i>2:first=np.repeat(first,order+1)
        assert min(e)>1-1.e-12 and min(budget-2*e)>-1e-12
        assert abs(prob.sum()-1)<1.e-12
        centered=2*(e-e@prob)
        v=centered**2@prob
        if i==2:
            first=centered.copy()
            assert abs(v-variance)<1e-14
        if not echo:
            assert abs(prob@e-1-i*(c-1))<1e-12
            assert abs((first*centered)@prob-variance)<1.e-13
    nn=(first*centered)@prob
    # swap in an independently prepared copy after contact 2, same full final marginal
    reset=(first@prob)*(centered@prob)
    assert abs(reset)<1.e-20
    print("reset covariance via product marginals",round(abs(reset),18),"two-station budget",round(2*budget,9))
    if echo:
        assert abs(v)+abs(nn)<1e-20
        v=nn=0.
    print('nodes echo c budget V2 V4 normalizedCov Pearson',order,echo,
          *(f'{x:.9g}' for x in (c,budget,variance,v,-nn/variance)),
          'undefined' if v<1.e-22 else '%.9g'%(-nn/sqrt(v*variance)))
for n in (10,24):check(n,.0001)
