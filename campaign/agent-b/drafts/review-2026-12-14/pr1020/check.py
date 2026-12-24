# B: LAW-0480 numbers and the moment bounds
import numpy as np
from math import sin, pi
alpha=1/137.035999177
s2=sin(2*pi*alpha)**2
k=[(-s2)**(n-2) for n in (3,4,5)]
print("kappa3,4,5", k, " A: -0.00210081, 4.41e-6, -9.27e-9")
print("third order: |pred|/sigma =", abs(k[0])/0.000031)
# Hausdorff bounds for eta in [0,1]: a=E eta, b=E eta^2, c=E eta^3
rng=np.random.default_rng(480); bad=0; tight_lo=tight_hi=1e9
for _ in range(200000):
    n=rng.integers(1,4); x=rng.random(n); w=rng.dirichlet(np.ones(n))
    a,b,c=(w*x).sum(),(w*x**2).sum(),(w*x**3).sum()
    lo=b*b/a; hi=b-(a-b)**2/(1-a)
    if not (a*a<=b+1e-12 and b<=a+1e-12 and lo<=c+1e-12 and c<=hi+1e-12): bad+=1
    tight_lo=min(tight_lo,c-lo); tight_hi=min(tight_hi,hi-c)
print("random discrete laws on [0,1]: violations", bad, " closest approach to lower/upper", tight_lo, tight_hi)
# lower bound attained by two-point law {0, x}; upper by {y, 1}
x=0.3; p=0.4; a,b,c=p*x,p*x*x,p*x**3; print("two-point {0,x}: c - b^2/a =", c-b*b/a)
y=0.2; p=0.6; a=p*y+(1-p); b=p*y*y+(1-p); c=p*y**3+(1-p); print("two-point {y,1}: hi - c =", b-(a-b)**2/(1-a)-c)
