"""Numerical location of regular grid in boosted interval. Integer height after selection."""
import numpy as np
from math import cosh,sinh,exp,ceil,sqrt,pi
def lattice(d,eta):
    # radius in lattice pitches for expected N under uniform translations
    a=(1024/(2 if d==2 else 2*pi/3))**(1/d)
    # lab tips at +/-(T,X), so |x-t|<T-X, transverse |y|,|z|<a
    T,X=a*cosh(eta),a*sinh(eta)
    tr=range(-ceil(a),ceil(a))
    off=range(-ceil(T-X),ceil(T-X)+1)
    tt=range(-ceil(T),ceil(T))
    p=np.array(np.meshgrid(tt,off,*([tr]*(d-2)),indexing='ij')).reshape(d,-1).T
    p[:,1]+=p[:,0]
    u=p+.5
    for sign in (-1,+1):
        dt=T+sign*u[:,0]
        dx=X+sign*u[:,1]
        ok=(dt>0)&(dt**2>dx**2+np.sum(u[:,2:]**2,axis=1))
        p=p[ok];u=u[ok]
    h=np.ones((len(p),2),dtype=int)
    for i,(t,*x) in enumerate(p):
        dt=t-p[:i,0]
        ds=dt**2-np.sum((p[:i,1:]-x)**2,axis=1)
        for j in (0,1):
            h[i,j]+=h[:i,j][(dt>0)&(ds>=1-j)].max(initial=0)
    return len(p),*map(int,h.max(axis=0))
print('grid d eta N strict inclusive')
for e in range(4):
    # Null grid half-cell shifted relative to lower corner
    a,b=[int(sqrt(2000)*exp(e*i)+.5) for i in (-1,1)]
    print('null',2,e,a*b,min(a,b),a+b-1)
for d in (2,4):
    for e in range(4):print('cartesian',d,e,*lattice(d,e))
