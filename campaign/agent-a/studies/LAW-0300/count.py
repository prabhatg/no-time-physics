"""Local 3+1-D null incidence source. Finite enumeration + rational/Arb checks."""
from fractions import Fraction as F
from itertools import product
from flint import arb as A,ctx
from scipy.stats import binom
ctx.prec=192
def ball(x):
    return A(x.numerator)/x.denominator
def B(d):return (4*d**3+6*d**2+8*d+3)//3
def vol(L):return L**2*(L**2+2)//3
def box(L,axis=0):
    for x in product(range(L),repeat=4):
        yield tuple(v+L*(axis==i+1) for i,v in enumerate(x))
def cone(n):
    for t in range(n):
        d=n-1-t
        for y in product(range(-d,d+1),repeat=3):
            if sum(map(abs,y))<=d:yield (t,*y)
def boundary(points):
    a={}
    for x in points:
        for j,s in product((1,2,3),(-1,1)):
            y=tuple(v-(i==0)-s*(i==j) for i,v in enumerate(x))
            a[x,j,s]=a.get((x,j,s),0)+1
            a[y,j,s]=a.get((y,j,s),0)-1
    return {k:v for k,v in a.items() if v}
def cov(x,y):return F(sum(v*y.get(k,0) for k,v in x.items()),12)
def V(L):return L**2*(2*L-1)
for L in range(1,9):
    x=boundary(box(L))
    v=cov(x,x)
    assert v==V(L)
    for i in range(1,5):
        assert cov(x,boundary(box(L,i)))==-F(L*L*(L-1),2 if i==1 else 6)
    assert sum(B(j) for j in range(L))==vol(L)==len(list(cone(L)))
    z=boundary(cone(L))
    assert cov(z,z)==B(L-1)
    assert cov(z,boundary(cone(L+2)))==F(B(L-1),2)
    # Adjacent cones shifted together with their base are a different test.
    assert cov(z,boundary((t+2,*y) for t,*y in cone(L)))==(-F(B(L-2)-B(L-3),2) if L>=3 else -F(1,2) if L==2 else 0)
    if L>=3:
        assert cov(z,boundary(cone(L-2)))==F(B(L-3),2)
print('direct incidence checks 1..8 passed')
for n in (8,16,10**6,10**60):
    b=F(V(n),n**4); c=F(B(n-1),vol(n))
    print('L, box alpha, cone alpha',n,*((8*A.pi()/3*ball(z).sqrt()).str(12) for z in (b,c)))
for p in ('.14162','.0080265'):
    print('uncompensated variance fraction for inherited alpha scale',p,(3*A(p)/(8*A.pi())).__pow__(2).str(10))
N=8
print('8, side doubling alpha ratio', (ball(F(V(16)*N**4,V(N)*16**4))).sqrt().str(12))
print('8->16 cone variances, covariance',B(7),B(15),cov(boundary(cone(8)),boundary(cone(16))))
def test(prob):
    alpha=(A(5)/A(2).sqrt()).erfc()/2
    import numpy as np
    ns=np.arange(20,30000)
    ks=binom.isf(float(alpha),ns,.5).astype(int)+1
    i=np.flatnonzero(binom.sf(ks-1,ns,float(prob))>.9)[0]
    n=int(ns[i]); k=int(ks[i])
    def sf(p):
        q=1-p
        t=q**n
        c=t
        for j in range(k-1):
            t*=p*(n-j)/(q*(j+1))
            c+=t
        return 1-c
    size,power=sf(A('.5')),sf(prob)
    assert size<alpha and power>A('.90')
    print('n, k, size, power',n,k,size.str(10),power.str(10))
for d in (2,6):
    r=F(N-1,d*(2*N-1))
    p=A('.5')+ball(r).asin()/A.pi()
    print('rho, opposite sign probability',-r,p.str(12))
    test(p)
