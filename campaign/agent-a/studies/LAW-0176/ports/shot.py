from flint import arb as A
from math import pi,sqrt
from scipy.special import roots_legendre
import numpy as np
p=A.pi()
print('mean', (3*p).str(13),'empty',(-3*p).exp().str(13),'CV', (2/(5*p)).sqrt().str(13))
print('rho, E paths, normalized diagonal / mean squared, not full variance')
for rho in (100,10**4,10**6,10**8,10**10):
    k=sqrt(pi*rho/24)
    vals=[]
    for n in (96,192):
        z,w=roots_legendre(n)
        t=(1+z)/2
        u=sqrt(min(k,8))*np.sin(pi*t/2)
        v=np.minimum(sqrt(8),sqrt(k)-u[:,None])*np.sin(pi*t/2)
        d=u[:,None]/sqrt(k)
        b=v/sqrt(k)
        cos=np.cos(pi*t/2)
        weights=np.outer(w,w)/4*(pi/2)**2*sqrt(min(k,8))*np.minimum(sqrt(8),sqrt(k)-u[:,None])*np.outer(cos,cos)
        ratio=np.sqrt((1-(d+b)**2)*(1-(d-b)**2))
        measure=weights*16/pi*u[:,None]*v*np.exp(-u[:,None]**4-v**4)
        m,r,s=[(measure*ratio**j).sum() for j in (1,3,5)]
        vals.append(np.array([3*pi*m,2/(5*pi)*s/(r*r)]))
    assert np.max(abs(vals[0]-vals[1]))<1.e-8
    print(rho,'%.9f %.9f'%tuple(vals[1]))
