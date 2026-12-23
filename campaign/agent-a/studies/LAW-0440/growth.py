"""Port word expansion, exact return sums, volume and dispersion."""
from math import comb,pi,sqrt,log
from fractions import Fraction as Q
from random import Random
from collections import defaultdict

def port(word,j,sign):
    # Sorted normal form of a word in commuting generator pairs.
    w=list(word)
    try: w.remove(-j*sign)
    except ValueError:
        w.append(j*sign);w.sort(key=abs)
    return tuple(w)

def ball(d,R,seed,threshold=True):
    # A keyed table implements the merge. A physical realization needs routing.
    r=Random(seed)
    current={():1}
    seen={()}
    cumulative=Q()
    for t in range(1,R+1):
        nxt=defaultdict(int)
        keys=list(current); r.shuffle(keys)
        for word in keys:
            for j in range(1,d+1):
                for sign in (-1,1):
                    nxt[port(word,j,sign)]+=current[word]
        seen.update(nxt)
        assert sum(nxt.values())==(2*d)**t
        cumulative+=Q(nxt.get((),0),(2*d)**t)
        if threshold and cumulative>=1:break
        current=nxt
    return t,len(seen),cumulative

def p(d,n):
    # Partition closed 2n-hop paths by the number of steps on the third axis
    b=comb(2*n,n)
    if d==1: return Q(b,4**n)
    if d==2: return Q(b*b,16**n)
    return Q(sum(comb(2*n,2*k)*comb(2*k,k)*comb(2*(n-k),n-k)**2 for k in range(n+1)),36**n)

def count(d,n):
    return sum(2**i*comb(d,i)*comb(n,i) for i in range(d+1))
for d in (1,2,3):
    t,V,S=ball(d,64 if d!=3 else 16,440)
    assert all(ball(d,t,i)==(t,V,S) for i in (3,17))
    assert sum(p(d,i) for i in range(1,t//2+1))==S and V==count(d,t)
    print('rank, depth, sites, cumulative, prior',d,t,V,float(S),float(S-p(d,t//2)))
    assert (S>=1>S-p(d,t//2)) if d<3 else S<1
n=32
s=sum(p(3,i) for i in range(1,n+1))
tail=4*(sqrt(3*pi)/4)**3/sqrt(n)
print('d3 first 32 even terms, tail bound, sum bound',float(s),tail,float(s)+tail)
assert s<Q(1,2) and tail<.33
for k in (8,16,32,64,128):
    print('scale, ball growth slope, return slope',k,log(count(3,2*k)/count(3,k),2),-2*log(float(p(3,2*k)/p(3,k)),2))
# Single path trigger probability from the convergent Green function.
from scipy.special import ive
from scipy.integrate import quad
def green(n,m):
    def f(u):
        x=2*(u**-2-1)
        return 2*ive(n,x)*ive(m,x)*ive(0,x)/u**3 if x<5e8 else 2/(4*pi)**1.5
    return quad(f,0,1,epsabs=1e-13,epsrel=1e-11)[0]
print('single walk return',1-1/(6*green(0,0)))
for k in [8,16,32,64,128]:
    a=green(k,0); b=green(k,k)
    print('scale, ratio, axis/diagonal potential coefficients',k,a/b,(4*pi*k*a-1)*k*k,(4*pi*sqrt(2)*k*b-1)*2*k*k)
