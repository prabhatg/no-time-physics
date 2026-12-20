"""Exploratory incidence-level alternative to multiplying an observed amplitude."""
import numpy as np
from scipy.special import roots_legendre
rng=np.random.default_rng(364200)
x,w=roots_legendre(16)
u=(x+1)/2
w=w/2
for p in (1,2):
    a=lambda t:(1+t)**p
    for n in (8,32,64):
        t=np.arange(n)[:,None]
        b=sum(16*a((t+v)/n)**4@(w*np.minimum(v,1-v)**3) for v in (u/2,1-u/2))
        s=(t+u)/n
        W=(6*s*(1-s)*a(s)**4)@w/n
        for N in (10**9,10**12):
            C=rng.poisson(N*b/n**4,(4096,n))
            z=C*n**4/N
            X=z**.25
            F=(3*X[:,0]-X[:,1])/2
            L=(3*X[:,-1]-X[:,-2])/2
            assert z.min()>0 and F.min()>0 and L.min()>0
            m=z.min(axis=1)
            r=m[:,None]/z
            D=r@W
            amp=(2**p)*np.sqrt(m/D)/(F*L)
            print('p n N',p,n,N,'relative bias rms q99 residual','%.8g %.8g %.8g'%(
                amp.mean()-1,np.mean((amp-1)**2)**.5,np.quantile(abs(amp-1),.99)))
            if n==32 and N==10**12:
                # condition on first calibration. Volume tuned to mean one accepted mark.
                # Independent Poisson splitting of counts for each stratum.
                J=65536
                raw=rng.poisson(W/D[0],(J,n))
                kept=rng.binomial(raw,r[0])
                assert np.all(kept<=raw)
                q=(kept.sum(1)==0)
                u0=(raw.sum(1)==0)
                print('raw empty retained empty newly linked /65536',u0.sum(),q.sum(),(q&~u0).sum())
                print('predicted rates %.9g %.9g'%(np.exp(-W.sum()/D[0]),np.exp(-1)))
                assert abs(q.mean()-np.exp(-1))<.01
                assert abs(u0.mean()-np.exp(-W.sum()/D[0]))<.01
