"""Synthetic, disjoint four-cells. L and T independently calibrated. Intervals cover no apparatus errors."""
from math import comb
from fractions import Fraction as Q
def tail(k,n,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
for name,a,b,p in [('clock',80,120,Q(3,5)),('ruler',80,160,Q(2,3))]:
    print(name,'baseline',a,'probe',b,'p',p,'P>=probe nominal,frozen',*[f'{float(tail(b,a+b,r)):.10g}' for r in (p,Q(1,2))])
    assert tail(b,a+b,p)>Q(1,2) and tail(b,a+b,Q(1,2))<Q(1,200)
