"""Independent SU(3) Weyl integration for a single auxiliary face."""
import numpy as np
r=np.exp(-8*np.arcsinh(.10652/2))
for n in [32,64,128]:
    x,y=np.meshgrid(np.arange(n)*2*np.pi/n,np.arange(n)*2*np.pi/n)
    z=np.exp(1j*np.stack([x,y,-x-y],axis=-1))
    tr=z.sum(-1)
    Haar=abs(np.prod(z-np.roll(z,1,-1),axis=-1))**2/6
    assert abs(Haar.mean()-1)<1e-12
    errors=[]
    for f in [0,.27,1.31,np.pi]:
        a=Haar/abs(np.prod(1-r*np.exp(1j*f)*z,axis=-1))**2
        err=max(abs(a.mean()-1/(1-r*r)),abs((a*tr).mean()/a.mean()-r*np.exp(-1j*f)),abs((a*(abs(tr)**2-1)).mean()/a.mean()-r*r))
        errors.append(err)
    print(n,'maximum absolute error below',next(t for t in [1e-12,1e-10,1e-8,1e-6,1e-4,.01,.1] if max(errors)<t))
assert max(errors)<1e-12
