"""Sparse recurrence with exact integer order counts, no dense inverse."""
from shared import get
import numpy as np
from functools import lru_cache
from flint import acb,arb,ctx
from math import comb
from fractions import Fraction as F
ctx.prec=160
n=1024
P,R=get(4,n,0)
p=np.rint(P*10**7).astype('int64')
d=p[:,0]-p[:,0,None]
r=(d>0)&(d*d>sum((x-x[:,None])**2 for x in p.T[1:]))
assert np.array_equal(R,r)
past=[set(map(int,np.where(c)[0])) for c in r.T]
future=[set(map(int,np.where(c)[0])) for c in r]
covers=[{j for j in u if not past[j]&u} for u in future]
U=[108,119];V=[478,729];Q=U+V
for i,a,b,j in [(10,62,69,108),(1,15,26,119),(478,886,895,1021),(729,942,972,1022)]:
    assert a in covers[i] and b in covers[i] and j in covers[a]&covers[b]
for i in U:assert set(V)<=covers[i]
X=p.tolist()
@lru_cache(None)
def weight(c):
    return sum(b*comb(c,j)*arb(3)**(j+1)*arb(97)**(c-j) for j,b in enumerate([1,-9,16,-8]) if j<=c)/100**(c+1)
def run(h):
    @lru_cache(None)
    def path(i,j):
        if i==j:return 1,acb(1)
        t,x=X[i][:2]
        z=acb(0);N=0
        for k in covers[i]&(past[j]|{j}):
            v,y=X[k][:2]
            q,s=path(k,j)
            z+=(acb(0,h*(t*y-v*x))/(20*10**14)).exp()*s
            N+=q
        assert N
        return N,z
    @lru_cache(None)
    def T(i,j):
        k,s=path(i,j)
        return weight(len(future[i]&past[j]))*s/k
    @lru_cache(None)
    def G(i,j):
        if i==j:return acb(-1)
        if j not in future[i]:return acb(0)
        M=future[i]&past[j]
        if i in Q:
            return sum((G(i,k)*T(k,j) for k in M|{i}),acb(0))
        return sum((T(i,k)*G(k,j) for k in M|{j}),acb(0))
    def K(i,j):return acb(0,1)*(G(i,j)-G(j,i).conjugate())
    def Fij(i,j):
        a=K(i,j)
        b=int(i==j)+sum((K(i,k)*K(k,j) for k in range(n)),acb(0))/4
        return (b+a)*(b-a).conjugate()/4
    a,b,c,d=[2*Fij(i,j).imag for i in U for j in V]
    ratio=a*d/(b*c)
    noise=[Fij(i,i).real for i in Q]
    assert min(a,b,c,d)>0 and min(noise)>arb(1)/4
    return [a,b,c,d,ratio]+noise
for h,row in zip((0,13),open('predict.log'),strict=True):
    y=run(h)
    def read(s):
        a=F(s)
        return arb(a.numerator)/a.denominator
    for v,s in zip(y,row.split()[1:],strict=True):assert abs(v-read(s))<arb(1)/10**9
    lo=24891 if not h else 25063
    assert lo<10000*y[4]<lo+1
    print(h,'ratio x10000 inside',lo,lo+1,'positive, local variances above 1/4')
