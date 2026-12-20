"""Wave flux and sequential null-screen calibration. Deterministic, no fitted p."""
from math import sin, sinh, sqrt
import mpmath as mp
import numpy as np
from scipy.stats import nbinom
mp.mp.dps = 45

def jac(k):
    if k == 0:
        return 1.
    z = sqrt(abs(k))
    return (sin(z) if k>0 else sinh(z))/z

def sample_moments(r, p):
    # Evaluate sum around mode via successive probability ratios.
    def omitted(k):
        return nbinom.cdf(L-1,k,p)+nbinom.sf(H,k,p)
    L = int(nbinom.ppf(1.e-13,r,p))
    H = int(nbinom.isf(1.e-13,r,p))
    tail = omitted(r) + r/(r-.25)*omitted(r+1)
    assert tail < 1e-10
    mode = int((r-1)*(1-p)/p)
    assert L<=mode<=H
    w = np.ones(H+1-L)
    n = np.arange(mode,H,dtype=float)
    w[mode+1-L:] = np.cumprod((n+r)/(n+1)*(1-p))
    n = np.arange(mode,L,-1,dtype=float)
    w[:mode-L] = np.cumprod(n/((n+r-1)*(1-p)))[::-1]
    w *= (1.-omitted(r))/np.sum(w)
    n = np.arange(L,H,dtype=float)
    c0 = mp.rf(r+.5,L)/mp.rf(r,L)
    values = np.ones(len(w))*float(c0)*sqrt(p)
    values[1:] *= np.cumprod(1+.5/(r+n))
    mean = np.sum(w*values)
    var = np.sum(w*(values-1.)**2)
    assert abs(mean-1) < 1e-9
    assert (1-p)/(4*r) <= var + tail + 1e-12
    assert var < 1/(4*r-1)
    return sqrt(var),tail

def capped(p):
    n=np.arange(256,dtype=float)
    c=np.ones(256)
    c[1:]=np.cumprod(1+.5/(n[1:]))
    return (1-p)**256,sqrt(p)*np.sum(p*(1-p)**n*c)

p0 = 1/256
for k,h in [(0,0),(1,1),(-1,-1),(1,-1),(4,-4),(7,-7),(-7,7)]:
    X,Y=jac(k),jac(h)
    assert min(X,Y)>1/16
    D=sqrt(X*Y)
    p=p0/D**2
    print('K %d %d  S1 S2 D p %.10g %.10g %.10g %.10g'%(k,h,X,Y,D,p))
    print('point gain, shift, angular ratios powers 0 1 2, cosine mean, cosine response')
    phase=sin(4*X)/(4*X)
    print(' '.join('%.10g'%x for x in (1/D,1/D-1,1/D,1,D,phase,D*phase)))
    print('hits, mean packets, relative SD, omitted variance bound')
    for r in [1,16,256,4096]:
        sd,error=sample_moments(r,p)
        print('%d %.8g %.8g %.3g'%(r,r/p,sd,error))
        if r==4096:
            assert sd < .01
    print('packets for .001 SD, necessary and sufficient %.9g %.9g'%((1-p)/4e-6/p,250001/p))
    print('cap 256 r=1 silent and relative mean %.9g %.9g'%capped(p))
    if k==7:
        assert phase>0
        assert abs(D-1)>.01
    if k==-7:
        assert phase<0
print('efficiency .81 multiplies inferred D by %.10g'%(1/sqrt(.81)))
