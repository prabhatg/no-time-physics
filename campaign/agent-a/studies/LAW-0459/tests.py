from math import exp,sqrt,pi,log
import numpy as np
from scipy.special import ndtr
from scipy.stats import binom,norm
def row(k,*v):
    print(k,*(f'{x:.9g}' for x in v))
def score(name,y,s,w,h):
    bf=sqrt(2*pi)*s/(2*w)*(ndtr((w-y)/s)-ndtr((-w-y)/s))*exp(.5*(y/s)**2)
    row(name,y,s,w,h,-.5*(y/s)**2,(2*y*h-h*h)/(2*s*s),bf,1/s**2)
print('y sigma prior_halfwidth test null_lnL_peak test_lnBF_null boxBF_null fisher')
score('LLR',-5.7e-12,7.7e-12,1e-10,1e-11)
score('pulsar',0,1.2e-11,1e-10,1e-11)
score('atom',.2e-9,3.9e-9,1e-7,1e-11)
score('alpha1',0,2.1e-5/1.96,1e-4,1e-5)
score('alpha2',0,1.6e-9/1.96,1e-8,1e-9)
_,y,s,limit=np.loadtxt('lee.tsv',skiprows=1)[1]
for h in [.67819558866,.05641886484]:
    score('Lee50',y,s,1,h)
    row('ceiling, pass',limit,h<limit)
    # ideal point-source fractional force at two radii
    x=np.array([1.,2.])
    H=np.stack([(1+x)*np.exp(-x),h*x*x*np.exp(-x)],axis=1)
    F=H.T@H/.01**2
    row('F_aa F_al F_ll sigma_lnrange',F[0,0],F[1,0],F[1,1],sqrt(np.linalg.inv(F)[1,1]))
T=40.7e6*3.08567758149e16/299792458
# predicted arrival delay u+T*(1-1/v)
for U in (10,100):
    def like(delta):
        z=1.74-T*delta/(1+delta)
        return (ndtr(z/.05)-ndtr((z-U)/.05))/U
    row('GW U T null left right BF_speed BF_c13',U,T,like(0),(1.74-U)/T,1.74/T,1/(2e-12*T*like(0)),2/(2e-12*T*like(0)))
for v in (sqrt(1.01),1/sqrt(1.01)):
    t=T*(1-1/v)
    dist=max(t-1.74,1.74-t-100,0)
    row('v delay lnBF_upper',v,t,-.5*(dist/.05)**2+10)
# static dipole and radiation in canonically normalized v=1 units
n=np.array([1.,0,0])
U=[np.eye(3),np.diag([1,-1,-1]),np.diag([-1,1,-1])]
E=[3*n@u@n-np.trace(u) for u in U]
assert E==[0,4,-2]
z,w=np.polynomial.legendre.leggauss(32)
for c,d,o in [(1,1,1),(.013,4,.26)]:
    contrast=4*pi*c*c*(E[1]-E[2])/d**3
    flux=2*pi*c*c*o**4*(w@(1-z*z))
    ratio=9*flux/(o**4*d**3*contrast)
    assert abs(ratio-1)<1e-13
    row('contrast flux transfer',contrast,flux,ratio)
row('invalid',binom.cdf(63,80,.95))
for name,gap,bias,sd in [('flux',.10,.01,.08),('SME',1e-11,1e-12,8e-12),('release',275.66,10,50)]:
    se=sd/8
    cut=bias+norm.isf(.005)*se
    power=ndtr((gap-bias-cut)/se)
    row(name+' se cutoff power_lower unconditional_lower',se,cut,power,power*binom.sf(63,80,.95))
    assert power*binom.sf(63,80,.95)>.99
# Two-particle TT Wightman weight for unit-normalized plus shear.
phi=np.arange(16)*2*pi/16
for s,m in ((1,0),(2,0),(1,.25),(1,.5)):
    v=sqrt(max(0,1-4*m*m/s))
    pp=s*v*v/4
    amp=2*pp*(1-z[:,None]**2)*np.cos(2*phi)/sqrt(2)
    weight=3*v/(16*pi)*(.5*w@(amp**2).mean(axis=1))
    assert abs(weight-s**2*v**5/(160*pi))<2e-15
    row('TT s m w',s,m,weight)
