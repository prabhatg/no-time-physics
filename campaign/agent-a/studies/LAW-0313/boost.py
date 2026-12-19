"""Rigorous finite strip rates for a tilted three-state gauge laboratory."""
from flint import arb as A,ctx
from itertools import product
from fractions import Fraction as F
from math import isqrt
ctx.prec=200
a=A(3).log()*4
b=3*a
def show(*xs):print(*(v.str(13) if isinstance(v,A) else v for v in xs))
def axial(n,p,q,charge):
    # Cost a per active cell, b*(p+q)/p per mismatch. Endpoints select the experiment.
    u=(-a).exp();v=(-b*(p+q)/p).exp()
    start,end=[(0,0),(1,0),(1,1)][charge]
    w=[A(int(j==start)) for j in range(3)]
    for _ in range(n):
        w=[(1 if j==0 else u)*(w[j]+v*(sum(w)-w[j])) for j in range(3)]
    return (w[end]+v*(sum(w)-w[end])).log()
def bounds(p,q,d,z):
    assert d%p==d%q==0
    def upper(c):
        return (p*p*axial(d//p,p,q,c)+q*q*axial(d//q,q,p,c))/(p+q)
    cost=[A(0),b*(p+q),min(a*d,2*b*(p+q))][z]
    return -upper(z),cost+upper(0)
def audit(p,q,d,t):
    # Quotient by (p*t,t) here q=1. Each cell indexed by height h=p*j-i and j mod t.
    assert q==1
    N=d*t
    def id(h,j):return (j%t)*d+h
    lines=[]
    for dh,dj in [(1,0),(p,1)]:
        for j in range(t):
            for h in range(dh):
                lines.append([id(i,j+(i-h)//dh) for i in range(h,d,dh)])
    for charge in [0,1,2]:
        ends=[(0,0),(1,0),(1,1)][charge]
        total=0;best=10**6
        for f in product(range(3),repeat=N):
            cost=N-f.count(0)
            for row in lines:
                s=[ends[0]]+[f[i] for i in row]+[ends[1]]
                cost+=3*sum(i!=j for i,j in zip(s,s[1:]))
            total+=81**(N+3*(2*N+t*(p+q))-cost)
            best=min(best,cost)
        assert best==t*[0,3*(p+q),min(d,6*(p+q))][charge]
        if charge==0:vac=total
        else:
            lo,hi=bounds(p,q,d,charge)
            r=(A(vac)/total).log()/t
            assert lo<r<hi
            show('finite p q d t charge rate',p,q,d,t,charge,r/a)
for p,d,t in [(1,2,3),(2,4,2),(4,4,2)]:
    audit(p,1,d,t)
for L in [2,4,5,6,7,8,10]:
    v=[]
    for p,q in [(1,1),(4,1)]:
        clock=isqrt(p*q);d=2*L*clock
        assert clock**2==p*q
        # Estimate duration and transverse separation from coordinate rank differences
        cells=(p*10+1-1)*(q*10+1-1)
        assert cells==(10*clock)**2 and (2*L)**2==d*d//(p*q)
        M,V=[[x/(a*clock) for x in bounds(p,q,d,z)] for z in [1,2]]
        show('L p q d Mmin Mmax Vmin Vmax',L,p,q,d,*M,*V)
        v.append((M,V))
    assert v[0][0][1]<v[1][0][0]
    if L>=7:assert v[0][1][1]<v[1][1][0]
