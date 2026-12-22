"""Prospective calculations only. No measurement residual is fitted."""
import math as m
import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri, roots_hermitenorm
z=ndtri(.975)
def power(x):
    return ndtr(x-z)+ndtr(-z-x)
D=brentq(lambda x:power(x)-.9,2,5)
print('two-sided size, D90 %.5f %.9f'%(power(0),D))
# Project a truncated reactor prior. All omitted tails beyond 35 SD.
def solar(n):
    v,w=roots_hermitenorm(n)
    u=.0852+.0024*v
    ok=(u>0)&(u<8/9)
    w=w[ok]/w[ok].sum()
    a=1-4/(3*(1+np.sqrt(1-u[ok])))
    mu=w@a
    return mu,m.sqrt(w@(a-mu)**2)
mu,p=solar(64)
assert max(abs(x-y) for x,y in zip((mu,p),solar(128)))<1e-13
print('TM1 forecast mean and SD from reactor %.9f %.9f'%(mu,p))
print('historical sensitivity previous .0064 only, miss .00929 %.6f'%power(.00929/.0064))
for a in [.00929,.010,.021]:
    print('miss %.5f total max %.8f independent experiment max %.8f'%(a,a/D,m.sqrt((a/D)**2-p*p)))
for factor,floor in [(1,0),(2,0),(2,.003),(2,.004),(5,.003)]:
    s=m.sqrt((.0064**2-floor**2)/factor+floor**2)
    total=m.hypot(s,p)
    print('exposure x%.0f fixed %.3f exp %.7f total %.7f powers %.5f %.5f %.5f'%
          (factor,floor,s,total,*[power(a/total) for a in (.00929,.010,.021)]))
print('neutron miss SD90 design power')
for a in [3.5,1]:
    print('%.3fe-22 %.7fe-22 %.6f'%(a,a/D,power(a)))
# Gaussian fixed-zero / Gaussian-offset evidence at design values in units of 1e-22.
for tau in [10/3,10,30]:
    def bf(r):
        return m.sqrt(1+tau*tau)*m.exp(-.5*r*r*tau*tau/(1+tau*tau))
    print("neutron tau %.6f BF0/free at hypothetical 0,1,3.5"%tau,*['%.6f'%bf(a) for a in (0,1,3.5)])
# Positive compact rivals t=0,...,K-1, equal per t. Hypothetical zero, s=1e-22.
# Bound convergence by splitting the head from the tail. Exact small illustrative K.
for K in [10,10**12,10**21,10**24,10**30]:
    # likelihood at zero increases monotonically, sandwich each block by endpoints
    m0=min(K,10000)
    def likelihood(j): return m.exp(-.5*(1e22/(6*(j+1)))**2)
    a=[(i*K)//m0 for i in range(m0+1)]
    lo,hi=[sum((v-u)*likelihood(v-1 if upper else u) for u,v in zip(a,a[1:]))/K for upper in [False,True]]
    print('uniform K 10^%d alternate/null range [%.7f,%.7f]'%(round(m.log10(K)),lo,hi))
s=.2
print('recoil mean, interaction, per cell goal %.6f %.6f %.7f'%(power(1/m.sqrt(s*s+.1**2+.093523**2)),power(1/(2*s)),1/(2*D)))
E=m.sqrt(.685+.315*27)
x=m.sqrt(.1)
gap=.5*m.log(m.expm1(-x)/m.expm1(-x/m.sqrt(E)))
goal=gap/D
print('z2 y=.1 logspeed miss %.7f SD90 %.7f'%(gap,goal))
for scale in [1,E]:
    x=m.sqrt(.1/scale)
    T=.5-x/(4*m.expm1(x))
    for floor in [0,.04]:
        base=.04**2+((.5-2*T)*.05)**2+floor**2
        gain=T*m.log(10)*m.hypot(.8,.2)
        bound=m.sqrt(goal**2-base)/gain
        print('scale %.4f shared %.2f independent component dex upper %.6f, power .10 dex %.6f'%
              (scale,floor,bound,power(gap/m.sqrt(base+(.1*gain)**2))))
# Historical acoustic convention conversion. No combination or direct lock score.
conv=146/76
print("SF6 A/N %.7f; delta in 1e-21 %.6f +- %.6f"%(conv,-.1*conv,1.1*conv))
print("SF6 SD90 per nucleon and per molecule %.6fe-22 %.6fe-22"%(3.5/D/conv,76*3.5/D))
print("direct and neutrino signed SD90 %.6fe-22"%(3.5/D))
print("TM1 separation historical in nominal JUNO errors %.5f"%((mu-.3036)/.0064))
