"""Dimensionless contrasts. Imaging uncertainty conditional on the published fit."""
import csv
from math import exp,log,pi,sqrt
from scipy.special import log_ndtr, ndtr
from scipy.optimize import brentq
from scipy.integrate import quad
with open('data.csv') as f:
    li,*other=csv.DictReader(f)
y,s=float(li['contrast']),float(li['sigma'])

def logpdf(z,s):
    return -0.5*(z/s)**2-log(s*sqrt(2*pi))

def logpoint(y,s,p,low=0.):
    if p==0: return logpdf(y,s)
    # work on the smaller tail, reflect when interval on right
    a,b=(low*p-y)/s,(p-y)/s
    if a>0: a,b=-b,-a
    hi=log_ndtr(b)
    return hi+log(1-exp(log_ndtr(a)-hi))-log(p*(1-low))

def odds(y,s,low=0.):
    return logpoint(y,s,1,low)-logpoint(y,s,.5,low)

def cut(s):
    return max(.5+2.32635*s,brentq(lambda z:odds(z,s)-log(100),.5,1.4))

for low in [0.,.7]:
    # Independent quadrature in product t=A*p, density -log(max(t,low))/(1-low)
    # under uniform p. Check point marginals by integrating Gaussian directly.
    for p in [.5,1.]:
        lp=logpoint(y,s,p,low)
        v=quad(lambda a:exp(logpdf(y-p*a,s)-lp)/(1-low),low,1,epsabs=1e-12,epsrel=1e-12)[0]
        assert abs(v-1)<1e-10
    q=quad(lambda p:exp(logpoint(y,s,p,low)),0,1,epsabs=1e-12,epsrel=1e-12)[0]
    q2=quad(lambda t:exp(logpdf(y-t,s))*(-log(max(t,low)))/(1-low),0,1,
            points=[low,y],epsabs=1e-12,epsrel=1e-12)[0]
    assert abs(q/q2-1)<1e-10
    print('A low %.1f log10 B1/half %.6f B1/free %.6f log10 B1/zero %.6f' %
          (low,odds(y,s,low)/log(10),exp(logpoint(y,s,1,low))/q,
           (logpoint(y,s,1,low)-logpoint(y,s,0))/log(10)))
print('lower 99%% %.7f, profiled log10 ratio %.6f'%(y-2.32635*s,.5*((y-.5)/s)**2/log(10)))
for sigma in [s,2*s,4*s,6*s]:
    t=cut(sigma)
    print('sigma %.4f threshold %.7f size %.7g powers at .8 and 1 %.7g %.7g bias to fail %.7f'%(
        sigma,t,ndtr((.5-t)/sigma),ndtr((.8-t)/sigma),ndtr((1-t)/sigma),y-t))
for z,err in [(0,s),(.5,s),(.75,s),(.8,s),(y,s),(.82,.04),(.78,.05)]:
    print('input %.2f sigma %.2f reject half %s log10 B %.6f'%(z,err,z>cut(err),odds(z,err)/log(10)))
for row in other:
    z=float(row['contrast'])/float(row['sigma'])
    print('%s signed z %.3f two-sided Gaussian log10 tail %.3f'%
          (row['source'],z,(log(2)+log_ndtr(-abs(z)))/log(10)))
print("Common transfer + unit magnitudes: He3 minus abs(He4) at .5 uK, independent z %.4f"%(
    (.078-.033)/(.003*sqrt(2))))
print('Distinct zero extra signals, not pooled')
for name,upper in [('VIP2Bayes',2.47e-43),('VIP2CLs',2.57e-43),('RS',1.7e-26),('C12gamma_per_year',1/5e31)]:
    print('%s upper %.5g ratio %g'%(name,upper,0/upper))
print('VIP2 first run z %.6f p_two %.6f Lzero/Lbest %.6f'%(
    41/66,2*ndtr(-41/66),exp(-.5*(41/66)**2)))
# Selection witness on a uniform phase grid. The two singles are flat.
import numpy as np
c=np.cos(np.arange(4096)*2*pi/4096)
accept=.8*(1-.79*c)/(1-.5*c)
observed=accept*(1-.5*c)
assert np.max(abs(observed/.8-(1-.79*c)))<1e-12
print('conditional acceptance range %.6f %.6f, total retained %.6f contrast %.6f'%(
    accept.min(),accept.max(),observed.mean(),-2*(observed*c).mean()/observed.mean()))
