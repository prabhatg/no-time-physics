"""Exploratory, unblinded injection on a fixed source after GR waveform division."""
import numpy as np
from math import pi,sqrt,log
from scipy.optimize import least_squares
rng=np.random.default_rng(441)
N=120
f=np.geomspace(25,350,N)
c=299792458
h=sqrt(4*log(3))*1.616255e-35/(c*sqrt(6))
x=6**1.5/(8*pi*sqrt(2))*(400*3.085677581491367e22/c)*(2*pi*f)**1.5*sqrt(h)
true=np.exp(-(1+1j)*x)
g=np.mean(np.exp(-x))
print('noiseless gain, distance Mpc, recovered strength',g,400/g,g)
def model(a,paired):
    G,intercept,time,chirp,phase=a
    return G*np.exp(1j*(intercept+time*f/100+chirp*(f/100)**(-5/3)-phase*x)-paired*phase*x)
def realvec(y):
    return np.r_[y.real,y.imag]
def fit(y,paired):
    r=least_squares(lambda a:realvec(model(a,paired)-y),[1.,0.,0.,0.,0.],max_nfev=120,
                    bounds=([.3,-3,-3,-3,-5],[2,3,3,3,5]),gtol=1e-11,xtol=1e-11,ftol=1e-11)
    G,P=r.x[0],r.x[-1]
    return (G,P*G,2*r.cost/N) if r.success and not r.active_mask.any() else None
for mode in (False,True):
    a=fit(true,mode)
    assert np.allclose(a[:2],[1,1] if mode else [g,g],atol=1e-8)
    print('paired, noiseless rms',mode,'%.9g'%np.sqrt(a[2]) if not mode else 'below-1e-9')
    if mode:assert a[2]<1e-18
# SNR refers to the unattenuated reference. Reuse each draw for both fits.
for snr in [100,300]:
    outcomes=[[],[]]
    for i in range(128):
        y=true+sqrt(N)/snr*(rng.normal(size=N)+1j*rng.normal(size=N))
        for mode in (0,1):
            ans=fit(y,mode)
            if ans:outcomes[mode].append(ans)
    for mode,L in enumerate(outcomes):
        m=np.array(L)
        print('SNR, paired, usable/128, strength mean and SD, mean chi2',snr,mode,len(L),
              *('%.5g'%v for v in (np.mean(m[:,1]),np.std(m[:,1],ddof=1),np.mean(m[:,2])*snr**2)))
