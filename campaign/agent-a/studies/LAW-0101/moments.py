"""Sector response moments, shot-to-shot conditioning and threshold insertions."""
import numpy as np,sys
from collections import Counter
from production import m,h,M,N,p
from math import pi,log
rows=np.loadtxt(sys.argv[1]).reshape(3,4,1600,9)
for mode,block in enumerate(rows):
    est=[]
    for ch in block:
        t=ch[:,4];rest=ch[:,3]-t
        pair=np.mean((t-t.mean())*(rest-rest.mean()))
        w=np.exp(-.2*t);w/=w.sum()
        est.append([t.var(),pair,pair+t.var(),w@t-t.mean(),w@rest-rest.mean()])
    print('mode var slice, covariance with rest, row sum, change in slice and rest',mode,
          np.mean(est,0),'SE',np.std(est,axis=0,ddof=1)/2)
    if mode==2:
        assert max(abs(np.array(est)[:,2]))<1e-12
        assert max(abs(np.array(est)[:,3:].sum(1)))<1e-10
# Exhaust all ways to distribute eight cells between three coupling labels.
alloc=[(a,b,8-a-b) for a in range(9) for b in range(9-a)]
for order in [0,1,2]:
    eq=Counter(tuple(sum(v*k**j for v,k in zip(A,[1,2,3])) for j in range(order+1)) for A in alloc)
    print('moment order, sectors, indistinguishable distinct pairs',order,len(eq),sum(v*(v-1)//2 for v in eq.values()))
def cw(mu):
    # Partial illustrative threshold subtotal. The mass dependence on K is a supplied counterexample.
    vals=np.array([h,p['W'],p['Z'],p['top'],m,p['m32']])
    deg=np.array([1,6,3,-12,N,-12]);c=np.array([1.5,5/6,5/6,1.5,1.5,1.5])
    def term(z):
        t=vals*np.exp(z)
        return sum(deg*t**4*(2*np.log(t/mu)-c))/(64*pi*pi)
    slope=sum(deg*vals**4*(4*(2*np.log(vals/mu)-c)+2))/(64*pi*pi)
    err=abs((term(1e-5)-term(-1e-5))/(2.e-5)/slope-1)
    H=.674*1.e5/3.085677581e22*6.582119569e-25
    print('scale partial CW, d/dlogK for unit slope, relative error, normalized C change',mu,term(0),slope,err,slope/(6*H*H*M*M))
    assert err<1e-8
for u in [h/2,h,2*h]:cw(u)
