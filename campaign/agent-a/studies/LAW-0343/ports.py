import numpy as np
from scipy.integrate import quad
from math import sin,pi
rng=np.random.default_rng(34323)
H=quad(lambda t:sin(pi*t)**5,0,1)[0]
vac=H**2/(2*pi)
v=np.array([1,-1j,0])
W=vac*np.outer(v,v.conjugate())
print('h vacuum %.11g'%vac)
def mode(t,x):
    u=np.sin(pi*t);w=np.cos(pi*t)
    return np.stack([u**4,4*u**3*w,12*u*u*w*w-3*u**4])*np.where((t>0)&(t<1),np.sqrt(2)*np.cos(pi*x),0)
def trial(n):
    t=rng.uniform(-2,1,n);x=rng.uniform(0,8,n)
    f=mode(t,x)
    A=np.zeros((3,3))
    for i in range(2):
        r=np.sqrt(rng.random(n))
        t+=r;x+=r*rng.uniform(-1,1,n)
        g=mode(t,x)
        A+=.75*(g@f.T)/n
        f=g
    d=A-A.T
    E=1j*(d-2*W.imag)
    vals,b=np.linalg.eigh(E)
    extra=(b*np.maximum(vals,0))@b.T.conjugate()
    R=W+extra
    assert abs(2*R.imag-d).max()<1e-10 and np.linalg.eigvalsh(R)[0]>-1e-10
    return [*d[np.triu_indices(3,1)],*extra.diagonal().real/vac]
with open('ports.dat','w') as out:
    for k in (10,14,18):
        s=np.array([trial(2**k) for _ in range(64)])
        for i,vv in enumerate(s):print(k,i,*['%.10g'%x for x in vv],file=out)
        e=s[:,3:].max(axis=1)
        print('log2n meanDelta meanAdded maxAddedMean SE p95 pass',k,*['%.9g'%x for x in [*s.mean(axis=0),e.mean(),e.std(ddof=1)/8,np.quantile(e,.95)]],e.mean()<.01)
