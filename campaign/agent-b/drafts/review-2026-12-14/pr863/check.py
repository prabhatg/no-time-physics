"""Agent B independent checks of LAW-0406 (#863)."""
import math
from fractions import Fraction as F
from functools import reduce
from math import gcd
from scipy.stats import norm
y = dict(Q=1,u=-4,d=2,L=-3,e=6,N=0,H=3); b = dict(Q=1,u=-1,d=-1,L=-3,e=3,N=3,H=0)
def best(d):
    m=None; arg=None
    for r in range(-20000, 20001):
        if r%6!=1 or r in (d,-d): continue
        w=[d*y[f]+(r-d)*b[f] for f in y]
        if reduce(gcd,w)!=1: continue
        v=F(abs(r-d),abs(r+d))
        if m is None or v<m: m,arg=v,r
    return m,arg
print("d, smallest nonzero |qn/qe|, attained at r, equals 1/(d+1)?")
for d in (1,3,5,7,11,17,23):
    m,r=best(d); print(f"  {d:3d} {str(m):>6s} r={r:6d} {m==F(1,d+1)}")
print("sharp family d=6t+5, r=6t+7:", all(best(6*t+5)[0]==F(1,6*t+6) for t in range(4)))
# combination of Baumann 1988 (free neutron) and Bressi 2011 (SF6), in units of 1e-21 e
xb, sb = -0.4, 1.1
xs, ss = -0.1*146/76, 1.1*146/76     # per-nucleon response -> per-neutron with N/A = 76/146
w1, w2 = 1/sb**2, 1/ss**2
print(f"SF6 in neutron units: {xs:.3f} +- {ss:.3f}; combined: {(w1*xb+w2*xs)/(w1+w2):.3f} +- {1/math.sqrt(w1+w2):.3f}")
z = norm.ppf(.975)+norm.ppf(.9)
print(f"90% power SD at 3.5e-22: {3.5/z:.4f}e-22; current SD ~1.0e-21 is {10/(3.5/z):.1f}x too large")
print(f"power of today's combined SD 0.98e-21 against 3.5e-22: {norm.cdf(0.35/0.976-1.96)+norm.cdf(-0.35/0.976-1.96):.3f}")
