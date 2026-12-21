"""Finite overlap rivals and charge-conditioned cyclic tests."""
from fractions import Fraction as F
from itertools import permutations,combinations,product
from collections import Counter
from math import prod
def avg(items):return F(sum(items),len(items))
def project(signs,sets):
    return tuple(sum(signs[i] for i in I) for I in sets)
star=[(0,1),(0,2),(0,3)]
loop=[(0,1),(0,2),(1,2)]
for name,law in [('charged',list(set(permutations((1,0,0,0))))),
                 ('symmetric',list(set(permutations((1,1,-1,-1)))))]:
    samples=[[project(a,L) for a in law] for L in (star,loop)]
    for i,j in combinations(range(3),2):
        assert Counter((r[i],r[j]) for r in samples[0])==Counter((r[i],r[j]) for r in samples[1])
    print(name,'all three pair tables coincide, sample size',len(law))
    for vals in samples:
        print('triple product',avg([prod(r) for r in vals]),'odd parity',sum(sum(r)%2 for r in vals))
    if name=='charged':assert Counter(samples[0])!=Counter(samples[1])
    else:assert Counter(samples[0])==Counter(samples[1])
# Conditional on independent spatial cells with symmetric signs but no pin:
# characteristic functions or fourth moments of ABC with one repeated port.
law=list(product([-1,1],repeat=4))
for sets in [star,loop]:
    vals=[project(a,sets) for a in law]
    E=lambda f:avg([f(*t) for t in vals])
    k=E(lambda x,y,z:x*x*y*z)-E(lambda x,y,z:x*x)*E(lambda x,y,z:y*z)-2*E(lambda x,y,z:x*y)*E(lambda x,y,z:x*z)
    print('unpinned symmetric: cumulant AABC',k)
    assert k==(-2 if sets==star else 0)
# One baryon and one antibaryon, pion pair, two neutrons and proton:
# exact multiplicities, no independent Poisson replacement.
events=[(1,1),(-1,-1),(0,1),(0,-1),(1,0),(1,0),(1,1)]
def uv(v):x,y,z=v;return x-y,x+y-2*z
def quart(a,c):return a**4-a*a*c*c
records=[]
for bins in product(range(3),repeat=len(events)):
    B,Q=[[sum(events[j][k] for j,t in enumerate(bins) if t==i) for i in range(3)] for k in range(2)]
    a,c=uv(B);b,d=uv(Q)
    P=6*a*a*b*b-a*a*d*d-b*b*c*c-4*a*b*c*d
    records.append((quart(a,c),quart(b,d),P,B[0],Q[0]))
print('baryon charge, total, events',tuple(map(sum,zip(*events))),len(records))
for tag,select in [('all',lambda row:True),('asymmetric',lambda row:row[3]>=2)]:
    sample=[row for row in records if select(row)]
    means=[avg([r[i] for r in sample]) for i in range(3)]
    print(tag,len(sample),'B Q mixed residuals',*(str(a) for a in means))
    assert (any(means))==(tag=='asymmetric')
# Independent homogeneous increments are dropped for a coordinated burst.
for k in [2,10**6]:
    p=F(1,100)
    cases=[(F(1,2*k),k,k),(F(1,2*k),-k,k),((1-F(1,k))*p,0,k*100),((1-F(1,k))*(1-p),0,0)]
    assert all(n>=abs(s) and (n-s)%2==0 for _,s,n in cases)
    assert sum(p for p,_,_ in cases)==1
    assert sum(p*s*s for p,s,n in cases)==k
    for s in [0,k,-k]:
        cond=sum(p*n for p,t,n in cases if s==t)/sum(p for p,t,n in cases if s==t)
        assert cond==k
    print('k, conditional N, Var(total), zero-endpoint no events, max jump squared for A<=880',k,cond,k,1-p,F(880**2,k))
