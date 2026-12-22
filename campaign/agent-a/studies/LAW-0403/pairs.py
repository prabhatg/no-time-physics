"""Exploratory design for theory-internal exposure test, no measured counts."""
from math import exp,sqrt
from scipy.stats import binom
from scipy.integrate import quad
q0=exp(-2)
q1=exp(-sqrt(2))
# 200 attempts, double-silence count only. Fixed exact central tails < .025.
n=200
lo=int(binom.ppf(.025,n,q0))-1
hi=int(binom.ppf(.975,n,q0))+1
def reject(p):
    return binom.cdf(lo,n,p)+binom.sf(hi-1,n,p)
print('n; reject independent if K<=lo or K>=hi; actual size and power')
print(n,lo,hi,'%.7f %.7f'%(reject(q0),reject(q1)))
print('K; likelihood shared/independent; shared/uniform-mixture; independent/uniform-mixture')
for p in [q0,q1]:
    k=round(n*p)
    z0,z1=[binom.pmf(k,n,q) for q in (q0,q1)]
    zf=quad(lambda u:binom.pmf(k,n,q0+u*(q1-q0)),0,1,epsabs=1e-13)[0]
    print(k,*('%.7g'%v for v in (z1/z0,z1/zf,z0/zf)))
