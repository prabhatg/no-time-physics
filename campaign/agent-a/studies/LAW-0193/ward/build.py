"""Propose outward enclosures by grouping the three spectators together."""
from math import comb
from fractions import Fraction as F
def c(n,j=0):return comb(2*n,n+j)
def conv(u,v):
    return [sum(comb(n,k)*u[k]*v[n-k] for k in range(n+1)) for n in range(min(len(u),len(v)))]
depth=96
one=[c(n) for n in range(depth+5)]
for m in [0,1]:
    t=conv(conv(one,one),one[m:])
    for h in [0,1]:
        p=2+2*m+2*h
        v=[t[i] if h==0 else 1024*t[i]-64*t[i+1]+t[i+2] for i in range(depth+1)]
        for j in range(4 if not m else 3):
            sums=conv([c(i+m,j) for i in range(depth+1)],v)
            val=sum(F(comb(p-1+i,i)*s,32**i) for i,s in enumerate(sums))/1024**(m+h)*4**(m*h)
            grid=10**16
            lo=int(val*grid)
            print(m,h,j,lo-1,lo+3)
