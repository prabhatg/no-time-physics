"""Exact rational checks. Standard library only."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict
from math import expm1,pi
pairs=list(combinations(range(3),2))
bits=list(product(range(2),repeat=3))

def diffs(a):
    return [a[i]-a[j] for i,j in pairs]
def cost(a,b):
    return sum(i*j for i,j in zip(diffs(a),diffs(b)))
def unit(i):
    return tuple(int(j==i) for j in range(3))
def neg(a): return tuple(1-x for x in a)
for a,b in product(bits,repeat=2):
    assert cost(a,b)==3*sum(i*j for i,j in zip(a,b))-sum(a)*sum(b)
    assert cost(a,b)>=-int(sum(a) in [1,2])-int({sum(a),sum(b)}=={1,2})
print("64 two-layer costs bounded")
for r in (F(1,100),F(1,4),F(1,2)):
    p={a:r**sum(a)*(1-r)**(3-sum(a)) for a in bits}
    joint=defaultdict(F)
    for i in range(3):
        a=unit(i)
        joint[(a,neg(a))]=joint[(neg(a),a)]=p[neg(a)]
        for j in range(3):
            if i!=j: joint[(a,unit(j))]=(p[a]-p[neg(a)])/2
    for a in (bits[0],bits[-1]): joint[a,a]=p[a]
    for a in bits:
        assert sum(joint[a,b] for b in bits)==sum(joint[b,a] for b in bits)==p[a]
        assert not any(map(sum,zip(*(diffs(a[i:]+a[:i]) for i in range(3)))))
    for k in range(3):
        ram,echo=(sum(v*(diffs(a)[k]+s*diffs(b)[k])**2 for (a,b),v in joint.items())/(4*r*(1-r)) for s in [1,-1])
        assert (ram,echo)==(F(1,2)-r,F(3,2)+r)
    print('veto',r,'optimal Ramsey/iid',ram,'echo/iid',echo)
# Pair-load matrix extension: every triple feasible, five nodes impossible
b=[1,1,1,-1,-1]
def sep(i,j): return F(1) if b[i]==b[j] else F(1,2)
for i,j,k in combinations(range(5),3):
    p,q,z=(1-sep(x,y) for x,y in [(i,j),(i,k),(j,k)])
    assert max(0,p+q-1,p+z-1,q+z-1)<=min(p,q,z)
def hyper(d):
    return sum(b[i]*b[j]*d(i,j) for i,j in combinations(range(5),2))
assert hyper(sep)==1
for a in product(range(2),repeat=5):
    s=sum(x*y for x,y in zip(a,b))
    assert hyper(lambda i,j:abs(a[i]-a[j]))==s*(1-s)<=0
print("all 10 triple loads extend separately, five-site joint cut violation",hyper(sep))
# Independently phased periodic tapes. Verify first passage with adaptive entries.
def hit(k,U,t):
    return (t+U)//k > (t-1+U)//k
def path(ks):
    sums=[0]*(len(ks)-1); count=0
    for U in product(*(range(k) for k in ks)):
        count+=1
        t=0
        for i,(k,j) in enumerate(zip(ks,ks[1:])):
            n=1
            while hit(k,U[i],t+n) or hit(j,U[i+1],t+n): n+=1
            assert n<=3
            t+=n
            sums[i]+=n
    av=[F(v,count) for v in sums]
    assert av==[(1+F(1,x))*(1+F(1,y)) for x,y in zip(ks,ks[1:])]
    print('periods',ks,'starts',count,'attempts/edge',*av)
for ks in [(5,6,7,8),(5,)*5,(7,6,5,6,7)]: path(ks)
r=-expm1(-9.8*6.37e6/299792458**2)
w=2.207e-25*299792458**2*2*pi/6.62607015e-34
d=5.391247e-44
print('Earth veto %.10g phase step %.10g iid loss per s %.10g'%(r,w*d,w*w*d*r*(1-r)))
print('lag required for 90 percent variance reduction at least %.7g'%(0.45*(1-r)/r))
