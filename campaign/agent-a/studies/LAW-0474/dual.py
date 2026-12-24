"""Full retained-label check using a joint positive-row distribution.
No LP, no de Finetti assumption, no averaging of distinct outside words."""
from fractions import Fraction as F
from collections import defaultdict
from math import comb
from itertools import permutations
from functools import cache

def coin(k):
    return [(j,F(comb(k,j),2**k)) for j in range(k+1)]

@cache
def R(z):
    d=defaultdict(F)
    d[1]=F(1,3)
    for j,w in coin(z-1):
        d[1+j]+=2*w/3
    return d

@cache
def zeros(n,z):
    T=defaultdict(F)
    if z==0:
        T[0,0,0]=F(n)
    else:
        for r,w in R(z).items():
            for v in permutations((0,r,r)):
                T[v]+=3*(n-z)*w/6
        if z>1:
            for j,w in coin(z-2):
                for v in permutations((1,1+j,2+j)):
                    T[v]+=2*n*(z-1)*w/6
    assert min(T.values())>=0 and sum(T.values())==n+(2*n-3)*z
    for v in T:
        # Realize a triple as counts of pairs AB, BC, CA with unused zeros.
        pairs=[sum(v)-2*t for t in v]
        assert all(t>=0 and t%2==0 for t in pairs) and sum(pairs)<=2*z
    for i in range(3):
        H=defaultdict(F)
        for t,w in T.items():
            H[t[i]]+=w
        assert H[0]==n-z
        for j in range(1,z+1):
            assert H[j]==2*(n-1)*z*R(z)[j]
    return H

@cache
def signs(n,z,f):
    # Marginal (positive zeros, negative flags) at any fixed laboratory.
    H=defaultdict(F)
    for r,w in zeros(n,z).items():
        a=F(1) if r==0 else (F(1,3)/R(z)[1] if r==1 else F(0))
        assert 0<=a<=1
        H[r,0]+=w*a
        for k,b in coin(f):
            H[r,k]+=w*(1-a)*b
    return H

@cache
def K(n,j,s):
    # Mean sign product over one fixed s-subset of n labels with j negatives.
    return F(sum((-1)**k*comb(j,k)*comb(n-j,s-k) for k in range(s+1)),comb(n,s))

def verify(n):
    checked=0
    for s in range(n+1):
        for z0 in range(n-s+1):
            for f0 in range(n-s-z0+1):
                # Unused outside letters may be either other flag, separately fixed.
                coef=0
                for l in range(s+1):
                    z,f=z0+l,f0+s-l
                    coef+=comb(s,l)*sum(w*K(z,z-r,l)*K(f,k,s-l)
                        for (r,k),w in signs(n,z,f).items())
                expected=n+(2*n-3)*z0 if s==0 else (2*n-1 if s==1 else 0)
                assert coef==expected,(n,s,z0,f0,coef)
                checked+=1
    print("N",n,"outside classes",checked,"coupling and column identities exact")
    signs.cache_clear()

if __name__=="__main__":
    for n in range(1,13):verify(n)
