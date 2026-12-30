"""Exact block metric, hidden reference phase, and cost. Energies in units of the signal gap."""
from fractions import Fraction as F
from itertools import product
from math import comb
def check(p):
    z=sum(p.values())
    p={i:F(v,z) for i,v in p.items() if v}
    mu=sum(x*w for x,w in p.items())
    var=sum(w*(x-mu)**2 for x,w in p.items())
    response=slack=0
    for x in p.keys() | {y+1 for y in p}:
        a,b=p.get(x,0),p.get(x-1,0)
        response+=2*a*b/(a+b)
        slack+=(a+b)/2*((b-a)/(a+b)-(2*(x-mu)-1)/(4*var+1))**2
    ceiling=4*var/(4*var+1)
    assert response+slack==ceiling
    if slack==0:
        n=max(p)-min(p)
        assert n.denominator==1 and len(p)==n+1 and 4*var==n
        assert all(w==F(comb(int(n),int(i-min(p))),2**int(n)) for i,w in p.items())
    return mu,var,response,ceiling
for n in range(41):
    a=check({j:comb(n,j) for j in range(n+1)})
    assert a[2]==F(n,n+1)
    if n in (1,2,4,8,40):print('binomial',n,*a)
print("split pair",*check({1:1,3:1}))
for n in (4,10,100):
    print('detuned',n,*check({F(1001,1000)*j:comb(n,j) for j in range(n+1)}))
count=equal=0
for p in product(range(4),repeat=6):
    if not any(p):continue
    mu,v,r,u=check(dict(enumerate(p)))
    count+=1
    equal+=int(r==u)
print('exact histograms and equalities',count,equal)
# Arbitrary pair of pure energy distributions. Conditional variance, linear prediction error.
def timing(A,B):
    def variance(d):
        return sum(x*x*p for x,p in d.items())-sum(x*p for x,p in d.items())**2
    a,b=variance(A),variance(B)
    block={}
    for x,p in A.items():
        for y,q in B.items():
            block.setdefault(x+y,{})[x]=p*q
    w=sum(sum(d.values())*variance({x:p/sum(d.values()) for x,p in d.items()}) for d in block.values())
    assert w*(a+b)<=a*b
    return w,block
A={0:F(1,5),1:F(1,5),5:F(3,5)}
B={0:F(1)}
for n in range(1,21):
    B={x:sum(d.values()) for x,d in timing(A,B)[1].items()}
    a=timing(A,B)[0]
    assert a==F(n,n+1)*F(124,25)
print('iid reference tests',n)
from math import sqrt,ceil,sin
from statistics import NormalDist
# Pool both outcomes after assigning edge events random signs. Central quadrature +/- phase.
w=[1,4,6,4,1]
amp=sum(sqrt(a*b) for a,b in zip(w,w[1:]))/16
change=.8*amp*sin(.1)
n=ceil(((NormalDist().inv_cdf(.995)+NormalDist().inv_cdf(.9))/change)**2)
print('pooled amplitude %.8g probability interaction %.8g per cell %d total %d'%(amp,change,n,4*n))
