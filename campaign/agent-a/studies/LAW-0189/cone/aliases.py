"""Gauge-local in Euclidean time and finite-range in space. Slab potential."""
import numpy as np
from math import cos,sin,pi,sqrt,asinh
rng=np.random.default_rng(189440)
for L in [4,6,8,10]:
    # Compact phases on one fine spatial slice. The identity holds on every slice.
    U=rng.uniform(-pi,pi,size=(3,2*L,2*L,2*L))
    g=rng.uniform(-pi,pi,size=U.shape[1:])
    def field(U):
        return np.stack([np.sin(U[a]+np.roll(U[b],-1,a)-np.roll(U[a],-1,b)-U[b]) for a,b in [(0,1),(0,2),(1,2)]])
    G=U+np.stack([np.roll(g,-1,a)-g for a in range(3)])
    B=field(U)
    assert np.max(abs(B-field(G)))<1.e-13
    penalty=sum(np.sum((np.roll(B,48,a)-B)**2) for a in range(1,4))/16
    assert (penalty==0)==(L in (4,6,8))
    print(L,'penalty per site divided by beta %.10g'%(penalty/(2*L)**3))
def dispersion(k):
    h=1+.25*(1-cos(48*k));u=sin(k/2);der=12*sin(48*k)
    return 4*asinh(sqrt(h)*u),(sqrt(h)*cos(k/2)+u*der/sqrt(h))/sqrt(1+h*u*u)
for k in [pi/96,pi/2+pi/96,pi/10]:
    e,v=dispersion(k)
    num=(dispersion(k+1.e-6)[0]-dispersion(k-1.e-6)[0])/(4.e-6)
    assert abs(num-v)<1.e-7
    print('fine k, free E, rival E, group speed',*('%.10g'%x for x in (k,4*asinh(sin(k/2)),e,v)))
