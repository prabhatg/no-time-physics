"""Illustrative apparatus constraints only. No observations, no test of origins."""
from math import asin,sin,pi,sqrt
from fractions import Fraction as F
from math import comb
def tail(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
# Nondestructive protocol tomography is not assumed. Use independent stop runs.
# 41 stops spaced by .05 action. Include time zero and two.
M=41
n=2000
alpha=0.025
u=1-(alpha/M)**(1/n)
r=sin(asin(sqrt(u))+.025)**2
print('zero hits, pointwise upper, simultaneous interpolated cap',n,M,'%.10f %.10f'%(u,r))
assert r<.01
v=1-(1/sqrt(2)-.2)**2
print('success upper at cap .01 and action 2 %.10f'%v)
p=F(743,1000)
assert v<float(p)
n=200
k=next(k for k in range(n+1) if tail(n,k,p)<=F(1,40))
print('signal_trials cutoff worst_tail power_if_success_.9',n,k,'%.10f %.10f'%(float(tail(n,k,p)),float(tail(n,k,F(9,10)))))
for x in [1,sqrt(3),sqrt(7)]:
    print('time in ns if g/2pi=1MHz %.8f'%(x*125))
