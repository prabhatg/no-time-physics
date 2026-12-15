"""Scalar determinants and kinetic projections, all coordinates in lattice units."""
from fractions import Fraction as Q
from itertools import permutations,product
from math import prod,log,sqrt,cos,sin,sinh,asinh,acosh,log1p,pi
import numpy as np
h=Q(25,16)
models={
    'I': [[h]*4]+[[Q(1)]*4 for _ in range(4)],
    'P': [[Q(1)]*4]+[[h if u==a else Q(1) for u in range(4)] for a in range(4)]}
def meanprop(weights,d,m2=0):
    return sum(1/(m2+sum(x*y for x,y in zip(row,d))) for row in weights)/5
for weights in models.values():
    for p in permutations(range(4)):
        assert sorted(weights)==sorted([[r[i] for i in p] for r in weights])
    for j in range(4):
        assert sorted(r[j] for r in weights)==[1,1,1,1,h]
for m2 in [Q(0),Q(1,100)]:
    for j in range(1,5):
        a,b=[meanprop(w,[2]*j+[0]*(4-j),m2) for w in models.values()]
        print('m^2',m2,'d=2 on', j, 'I P', a,b,'contrast %.9f'%(b/a-1))
        assert (a==b)==(j==1)
print('axial massless speeds')
for key,W in models.items():
    print(key,*[sqrt(r[1]/r[0]) for r in W])

# d_i on four sites is 0,2,4,2 or two copies each of 2±sqrt(2) after twist.
# Multiply eigenvalues of 400 K in Z[sqrt(2)], no rounding or spectral truncation.
def exact(r,n):
    a,b=1,0
    k=[int(400*t) for t in r]
    assert all(t==400*o for t,o in zip(k,r))
    for p in product(range(4),repeat=4):
        x=4+sum((2 if i<n else (0,2,4,2)[j])*k[i] for i,j in enumerate(p))
        y=sum((-1 if p[i] in [0,3] else 1)*k[i] for i in range(n))
        a,b=a*x+2*b*y,a*y+b*x
    assert b==0 and a>0
    return a
def exactratio(W,n):
    return Q(prod(exact(r,0) for r in W),prod(exact(r,n) for r in W))
def logq(q):
    return log(q.numerator)-log(q.denominator)
# For a second evaluator concentrate each holonomy on a seam.
coords=np.indices((4,)*4).reshape(4,-1)
a=np.arange(256)
phase=np.exp(1j*np.random.default_rng(184).normal(size=len(a)))
def matrix(r,n,transform):
    Z=np.eye(256,dtype=complex)*.01
    for i,t in enumerate(r):
        t=float(t)
        b=a+4**(3-i)*(1-4*(coords[i]==3))
        u=np.where((i<n)&(coords[i]==3),-1.,1.)
        if transform:u=u*phase*phase[b].conj()
        Z[a,a]+=2*t
        Z[a,b]-=t*u
        Z[b,a]-=t*u.conj()
    return 2*np.log(np.linalg.cholesky(Z).diagonal().real).sum()
def dense(W,n,g):
    return sum(matrix(r,0,g)-matrix(r,n,g) for r in W)
print('twisted axes n, log weights rel trivial, P−I log, weight ratio P/I')
for n in range(5):
    B=[]
    for W in models.values():
        b=exactratio(W,n)
        for g in [False,True]:
            assert abs(logq(b)-dense(W,n,g))<1e-8
        B.append(b)
    assert (B[0]==B[1])==(n==0)
    print(n,'%.10f %.10f %.10f %.10f'%(logq(B[0]),logq(B[1]),logq(B[1]/B[0]),B[1]/B[0]))

def scalar(m,k,b):
    d=[4*sin(x/2)**2 for x in k]
    y=sum(d)
    return 2*asinh(.5*sqrt((m*m+y-b*(d[0]*d[1]+d[0]*d[2]+d[1]*d[2]))/(1-b*y)))
def wilson(m,k):
    v=m+sum(1-cos(j) for j in k)
    return acosh(1+(v**2+sum(sin(j)**2 for j in k))/(2*(1+v)))
print('mass symbol rest curvature c^2, sqrt, direct at 1e-4')
for m in [.1,.5,1.]:
    for name,b in [('I',0),('corner',1/16),('Wilson',None)]:
        if b is None:
            E=lambda k:wilson(m,k)
            E0=log1p(m);w=m+1
            factor=1/w+(1-1/w**2)/2
        else:
            E=lambda k:scalar(m,k,b)
            E0=2*asinh(m/2)
            factor=1+b*m*m
        k=1e-4
        c2=E0/sinh(E0)*factor
        test=(E([k,0,0])**2-E0**2)/k**2
        assert abs(test-c2)<1e-6
        print(m,name,'%.10f %.10f %.10f %.10f'%(E0,c2,sqrt(c2),test))
