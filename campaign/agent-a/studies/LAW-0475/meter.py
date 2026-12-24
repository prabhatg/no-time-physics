"""Conditional selector attack. All probabilities are exact, no Monte Carlo."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

def rail(n, swap, eps=F(0)):
    # copy pre-routing tag, permute labels, select X on first n destinations
    r=F(n,2*n-1)
    P=list(range(2*n-1))
    for i in range(swap):
        P[i],P[n+i]=P[n+i],P[i]
    assert sorted(P)==list(range(2*n-1))
    tag=[int(j<n) for j in P]
    x=sum(tag[:n])
    y=sum(tag[n:])
    assert x+y==n
    # degrade a fraction of listeners, keeping their unconditional distribution
    assert 0<=eps<=(1-r)/3
    d=3*eps/(1-r)
    listener=(1-d)*F(2,3)+d*F(1,3)
    def measure(a,b):
        t=F(a,b)
        return (listener*(1-t)+(F(2,3)+F(1,3*n))*t,
                (1-t)/2+t/(4*n), (1-t)/4)
    v=measure(x,n)
    e=measure(y,n-1)
    assert [r*a+(1-r)*b for a,b in zip(v,e)]==[F(2,3)+r/(3*n)-eps,F(1,4),(1-r)/4]
    lo=-F(n-1,3*n*n)-eps/r
    hi=F(1,3*n)+eps/(1-r)
    assert lo<=v[0]-e[0]<=hi
    if swap==0:assert v[0]-e[0]==hi
    if swap==n-1:assert v[0]-e[0]==lo
    return [v[0],e[0],v[2],e[2],r*v[2]/((1-r)/4)]

def battery(n):
    # K is the number of empties. Use an independent fair-bit input for each partner.
    r=F(n,2*n-1)
    dist=[(1-r)*comb(n,k)/2**n+r*(F(3,4) if k==0 else F(1,4) if k==1 else 0) for k in range(n+1)]
    assert sum(dist)==1
    assert sum(p*(4*k-n) for k,p in enumerate(dist))==0
    var=sum(p*(4*k-n)**2 for k,p in enumerate(dist))
    assert var==3*n+n*(n-1)*(4*(1-r)-1)
    # Record blank energy E0. Nonempty costs -1, empty +3. Energy-conserving
    # maps swap each ready state at J=3n with its unique result at J=4n-4K.
    for k in range(n+1):
        j=4*n-4*k
        assert 0<=j<=4*n and j+(4*k-n)==3*n
    return var

def cdf(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))

if __name__=='__main__':
    for n in range(2,33):
        r=F(n,2*n-1)
        for eps in [F(0),F(1,1000),(1-r)/3]:
            for k in range(n):rail(n,k,eps)
        var=battery(n)
        if n<=5:
            print("N",n,"variance in gap squared",var)
            for k in (0,n-1):print("swaps",k,"pV pE pairV pairE VgivenPair",*rail(n,k))
    print("all permutations by overlap count and three deficits checked at N=2..32")
    err=F(1,100)
    for p in [F(0),F(3,5),F(1)]:
        q=err+(1-2*err)*p
        print("P(V|00)",p,"observed",q,"P(<=1/12) %.10g"%float(cdf(12,1,q)))
