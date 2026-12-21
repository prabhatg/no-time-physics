"""Exploratory extra reading after 0372. Original visible records exactly tied."""
from previous import make,rate,product,predict,launch,mom
import numpy as np
rng=np.random.default_rng(37360)
for mu in (10**2,10**6,10**8):
    hits=np.zeros(2,dtype=int)
    total=pairs=0
    for nx,ny,off,L in product(rate,rate,(-7,6),(1.5,3,4.5)):
        rows=make(nx,ny,off,L,'nominal')[0]
        assert rows==make(nx,ny,off,L,'longfit')[0]
        pairs+=1
        # Independent, stable reference delay spanning the nominal round trip.
        # Future record stored locally at X. No Y time reference used.
        ref=rng.poisson(mu,2048)
        for i,f in enumerate([1.,1.01]):
            echo=rng.poisson(mu*f**4,len(ref))
            # A separate 0.2 baseline latency can hide the longer echo if free.
            assert abs(2*L+.2-(2*f*L+.2-2*(f-1)*L))<1e-12
            hits[i]+=sum((ref>0)&(echo>0)&((echo>ref*1.005**4)==bool(i)))
        total+=len(ref)
    print('mean, original ties, per class, nominal, longer',mu,pairs,total,*hits)
    assert pairs==54
    if mu>=10**6:assert min(hits)>.999*total
