"""Exploratory synthetic likelihood. All three competitors use identical marginals."""
import numpy as np
def F(t):return np.exp(-t)*(1-9*t+8*t*t-4*t**3/3)
rng=np.random.default_rng(7640360)
mu=64
z=np.exp(1j*np.arcsin(3/mu))
contrast=np.exp(mu*(z.real-1))
loss=0.
print('s xi signal E[XY] counts ++,+-,-+,-- independent extra deviance')
for s in (0,.5,1):
    for t in (.25,1):
        q=1+s*(z-1)
        # X reads a phase quadrature. Y is an ideal binary meter of signed f/16.
        # X,Y independent given mark counts. Both marginals held fixed in null.
        ey=F(t)/16
        exy=contrast*(F(t*q)/16).imag
        def cells(c):
            return np.array([(1+y*ey+x*y*c)/4 for x in [1,-1] for y in [1,-1]])
        p=cells(exy)
        r=cells(0)
        assert min(p)>0 and abs(p.sum()-1)<1e-12
        assert np.allclose(p.reshape(2,2).sum(axis=0),r.reshape(2,2).sum(axis=0))
        assert np.allclose(p.reshape(2,2).sum(axis=1),r.reshape(2,2).sum(axis=1))
        n=rng.multinomial(1_000_000,p)
        dev=2*n@np.log(p/r)
        print(s,t,'%.8f'%exy,*n,'%.6f'%dev)
        loss+=dev
print('relative -2 log L (+2k, k=0) independent, active, classical shared',round(float(loss),6),0,0)
