import numpy as np
L=128
ms=np.array([2,8,16,32,64])
d=2-2*np.cos(np.arange(L)*2*np.pi/L)
i,j,k=np.meshgrid(d,d,d,indexing='ij',sparse=True)
s=i+j+k-3*(i*j+i*k+j*k)/16
s[0,0,0]=np.inf
g=(1/s).sum(axis=(1,2))/L**3
for m in ms:
    coul=g@d[(np.arange(L)*m)%L]
    harmonic=m*m/L**3
    wt=1.5*m-coul-harmonic
    lower=(13*m-4)**2/(16*(13*m+4))
    print('m %d Coulomb %.9f harmonic %.9f transverse %.9f lower %.9f'%(m,coul,harmonic,wt,lower))
    assert wt>lower
