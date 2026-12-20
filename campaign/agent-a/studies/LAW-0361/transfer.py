"""Exploratory finite signed multiplet, passive vacuum and far-field sink accounting."""
from math import pi,log,log1p,sqrt
import numpy as np
from scipy.special import entr
from detector import collision,F,phi
for b in (1,4/sqrt(6),2):
    v=13*b/12
    I=52*b*log(v/b)
    def integ(R,t):return R*log1p(t/R)+t*log1p(R/t)
    for R in (1e2,1e4,1e6):
        estimate=52*integ(R,b)-48*integ(R,v)
        assert 0<I-estimate<6*b*b/R
    print('b,vector b,net M,net at 1e6,g,scalar F/z at unit Planck',*(f'{x:.8f}' for x in (b,v,I,estimate,12*pi/I,1/(1+I/(12*pi*b)))))
# Balanced weak-field tidal trace. Conditional expectation routes equal energy.
from scipy.stats import poisson
for t in (.25,1):
    a=collision(t/64)
    w=poisson.pmf(np.arange(len(a)),64); w/=sum(w)
    P=np.vstack([((1+a)/2)**2,((1-a)/2)**2,(1-a*a)/2])@w
    assert abs(P.sum()-1)<1e-11
    # Sources symmetrically stored at radius R, 2R or 4R in two reversed assignments
    U=np.array([2,.25,2/64])
    plus=P@U;minus=P@U[[1,0,2]]
    assert abs(plus-minus-1.75*F(t)/sqrt(402))<1e-12
    print('xi, probabilities, entropy nats, both tidal responses, contrast',t,*(f'{x:.9f}' for x in (*P,entr(P).sum(),plus,minus,plus-minus)))
# central counterterm for two background histories; all conditional matter probs invariant
for r in (0.,.5,1.,2.):
    amplitudes=np.array([1,1j])/sqrt(2)
    state=np.kron(np.array([1,np.exp(1j*r)])/sqrt(2),amplitudes).reshape(2,2)
    assert np.max(abs(abs(state)**2-.25))<1e-12
    print('phase, plus-background detection',r,round(float(sum(abs(state.sum(axis=0))**2)/2),9))
# 0360 six rulers density attack. Independent clocks with repeated known proper standards.
for r,q in ((.125,1),(.125,.64),(.25,1)):
    u=q*(.25-r*r)**2
    est=sqrt(.25-sqrt(u))
    fixed=sqrt(.25-sqrt(u/q))
    print('radius, local density ratio, blind radius, corrected',r,q,est,fixed)
    assert abs(fixed-r)<1e-12
# Exploratory determinant audit. Compare an identical observed Gaussian sector
# before and after the auxiliary factor, with no change of probe coupling.
for b in (1.,13/12):
    worst=0
    for z in np.logspace(-5,5,41):
        K=np.array([[b,-b],[-b,z+b]]) # y, phi
        F=b*z/(z+b)
        G=1/z+1/b
        errs=[abs(1-np.linalg.inv(K)[0,0]/G),abs(1-np.linalg.det(K)/(z*b)),
              abs(log(F/b)+log(z+b)-log(z))]
        worst=max(worst,*errs)
    assert worst<1e-9
    print('Schur test, b, 41 modes, relative and log errors below 1e-9',b)
# Exact integration of normalized log at auxiliary-restored determinant
for Rcut in [10,100,1000]:
    marginal=52*integ(Rcut,1)-48*integ(Rcut,13/12)
    restored=4*Rcut*(1-log(Rcut))
    print('R, marginal, full sharp spectral integral in same reference units',Rcut,round(marginal,7),round(restored,7))
