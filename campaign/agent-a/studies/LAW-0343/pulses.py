"""Independent active-event Palm queries, using common random numbers across masses."""
from math import pi, sqrt, cos, sin
from scipy.integrate import quad
from scipy.special import eval_genlaguerre
import numpy as np
rng=np.random.default_rng(34301)
def fmt(*xs):return ' '.join('%.9g'%x for x in xs)
def pulse(t):
    return np.where((t>0)&(t<.25),np.sin(4*pi*t)**2,0.)
def target(p,m):
    w=sqrt(p*p+m*m)
    return quad(lambda t:sin(4*pi*t)**2*(sin(w*(1-t))/w if w else (1-t)),0,.25,epsabs=1e-14)[0]
def hop(N,D,b):
    r=D*np.sqrt(rng.random(N));u=rng.uniform(-1,1,N);a=rng.uniform(0,2*pi,N)
    return r*(np.cosh(b)+np.sinh(b)*u),r*(np.sinh(b)+np.cosh(b)*u),r*np.sqrt(1-u*u)*np.sin(a),r*np.sqrt(1-u*u)*np.cos(a)
def test(b,D,lam,output):
    N=16384;B=64
    keys=[(p,m) for p in [0,6] for m in [0,3,12,40]]
    arr=[]
    for i in range(B):
        role=rng.integers(3,size=N)
        r,x,y,z=hop(N,D,b);R,X,Y,Z=hop(N,D,b)
        # backtracking first from Z to Y, or Y to X
        t=r+R;sq=np.maximum(0,t*t-(x+X)**2-(y+Y)**2-(z+Z)**2)
        gate=(role==2)&(t>.75)&(t<1)
        # cap D covers pilots only in launch frame for totals <=D
        n=rng.poisson(lam*sq[gate]/(4*D*D))
        direct=.75*D*D*(role!=0)*pulse(1-r)
        tail=-.75*D**4*pulse(1-t[gate])
        assert not np.any(pulse(1-r[r>1]))
        trials=[]
        for p,m in keys:
            g=direct*np.cos(p*x)
            if m:
                h=eval_genlaguerre(n,1,m*m*D*D/lam)/(n+1)
                g[gate]+=tail*m*m*np.cos(p*(x[gate]+X[gate]))*h
            trials.append(g.mean())
        arr.append(trials)
        print(fmt(b,D,lam,i,*trials),file=output)
    for (p,m),v in zip(keys,np.transpose(arr)):
        tt=target(p,m)
        sd=v.std(ddof=1);se=sd/sqrt(B)
        rel=np.mean((v-tt)**2)**.5/abs(tt)
        print('boost D lambda p m target mean SE z relRMS lo hi passes',fmt(b,D,lam,p,m,tt,v.mean(),se,(v.mean()-tt)/se,rel,*np.quantile(v,[.025,.975])),abs(v.mean()-tt)<5*se,rel<.05)
# Fixed D=2 for both frames covers exp(.6) times T.
with open('pulses.dat','w') as f:
    for args in [(0,1,64),(0,1,1024),(0,2,1024),(.6,2,1024)]:test(*args,f)
# Geometric cross-check by direct ray incidence. No Poisson shortcut.
for t,x in [(.8,0),(.8,.4),(.8,.75),(.8,.8)]:
    r,q,y,z=hop(300000,1,0)
    actual=((r<=t)&((t-r)**2>=(x-q)**2+y*y+z*z)).mean()
    prob=(t*t-x*x)/4
    print('literal',fmt(t,x,prob,actual))
    assert abs(actual-prob)<5*sqrt(prob*(1-prob)/len(r))+1e-10
