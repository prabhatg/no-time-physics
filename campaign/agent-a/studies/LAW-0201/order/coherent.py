from flint import arb as A,ctx
import numpy as np
from itertools import combinations_with_replacement
ctx.prec=148
M=[100,150,199];L=64
def blocks(a):
    return [(2*(A.pi()*i/L).sin()/a)**2 for i in range(L//2+1)]
def size(i,j,k):
    return (1 if i==k else 3 if i==j or j==k else 6)*(1 if i in (0,32) else 2)*(1 if j in (0,32) else 2)*(1 if k in (0,32) else 2)
a=A.pi()/8
x=blocks(a)
triple=list(combinations_with_replacement(range(33),3))
f=[x[i]+x[j]+x[k] for i,j,k in triple]
w=[size(*seq) for seq in triple]
assert sum(w)==64**3
phase={m:[(r+(A(m)/100)**2).sqrt()*a/2 for r in f] for m in M}
law=[(0,0)]+[(m,d) for m in M for d in range(1,61)]
from random import Random
idx=list(range(len(f)))
Random(2012).shuffle(idx)
# If the partial modulus plus the unused mass is already below .9999 stop.
def test(m,d,r,k):
    t=u=A(0)
    left=64**3
    for l,j in enumerate(idx):
        s,c=(phase[m][j]*d-phase[r][j]*k).sin_cos()
        t+=w[j]*s;u+=w[j]*c
        left-=w[j]
        if (l+1)%16==0 and ((t*t+u*u).sqrt()+left)*10000<9999*64**3:return None
    return (t*t+u*u).sqrt()/64**3
large={}
for i,m in enumerate(M):
    for r in M[:i]:
        for d in range(1,61):
            for k in range(1,61):
                z=test(m,d,r,k)
                if z is not None:
                    if z<A(9999)/10000:continue
                    assert z<A(999977)/1000000
                    print('large',m,d,r,k,int((10**12*z).ceil().unique_fmpz()),flush=True)
                    for key in [(m,d),(r,k)]:large[key]=1+large.get(key,0)
assert max(large.values())<=2
print('large row bound',max(large.values()))
