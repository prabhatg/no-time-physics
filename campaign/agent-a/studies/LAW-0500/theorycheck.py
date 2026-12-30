"""LAW-0500. Independent checks of geometric marks, terminal phases and phase averaging."""
from math import sqrt, cos, sin, pi, prod, exp
from cmath import exp as phase
from itertools import product
from random import Random
from fractions import Fraction as F
rng=Random(500)
edges=[(0,1),(1,2),(2,0)]

def packet(q,theta,n):
    return [sqrt((1-q)/(1-q**n))*q**(.5*j)*phase(1j*j*theta) for j in range(n)]
def inner(u,v):
    return sum(x.conjugate()*y for x,y in zip(u,v))
def read(U):
    g=[inner(U[i],U[j]) for i,j in edges]
    return [abs(x)**2 for x in g],prod(g)
def law(a,b,c):return (a*b+b*c+c*a-a*b*c)/2
def det(a,b,c):return 1-a*a-b*b-c*c+2*a*b*c
def H(q,r,a):
    return (1+q*r-(1-q)*(1-r)/a)/(2*sqrt(q*r))
def twirl(q,r,n=None):
    if n is None:return (1-q)*(1-r)/(1-q*r)
    p,rp=packet(q,0,n),packet(r,0,n)
    return sum(abs(x*y)**2 for x,y in zip(p,rp))

def plate(j):
    e=(7+4j*sqrt(11))/15
    t=(2j/(3*sqrt(5)))/(.25+e/12)
    if j==0:return 1
    if j%2==0:return -1
    return t if j==1 else t*e
for D in [64,128]:
    U=[packet(.5,t,D) for t in (0,pi,pi/2)]
    U2=U[:2]+[[plate(j)*abs(x) for j,x in enumerate(U[2])]]
    assert max(abs(abs(x)-abs(y)) for x,y in zip(U[2],U2[2]))<1e-12
    for k,states in enumerate([U,U2]):
        a,t=read(states)
        assert max(abs(x-y) for x,y in zip(a,[1/9,1/5,1/5]))<1e-12
        target=[1/25-4j/75,1/135-4j/(27*sqrt(5))][k]
        assert abs(t-target)<1e-12
        print("D %d plate %d loop %.9f %+.9fi rule %.9f"%(D,k,t.real,t.imag,law(*a)))
        # Resolved SWAP term for marks 0,4 in packets 1,3
        u,v=states[0],states[2]
        p=2*(u[0].conjugate()*v[0]*u[4]*v[4].conjugate()).real
        print("0,4 exchange %.8f"%p)
    # Minimal vacuum-anchor rival.
    q=[packet(0,0,D),packet(.5,0,D),packet(.5,pi,D)]
    q2=q[:2]+[[abs(x)*(1 if j==0 else (-7+4j*sqrt(2))/9) for j,x in enumerate(q[2])]]
    for k,states in enumerate([q,q2]):
        a,t=read(states)
        assert max(abs(x-y) for x,y in zip(a,[.5,1/9,.5]))<1e-12
        assert abs(t-[1/6,1/18+1j*sqrt(2)/9][k])<1e-12
# Test independent phase averaging by a roots-of-unity grid for each source.
for d in (4,8,16):
    U=[packet(.5,2*pi*k/d,d) for k in range(d)]
    G=[[inner(x,y) for y in U] for x in U]
    a=sum(abs(z)**2 for row in G for z in row)/d**2
    t=sum(G[i][j]*G[j][k]*G[k][i] for i,j,k in product(range(d),repeat=3))/d**3
    assert abs(a-twirl(.5,.5,d))<1e-12
    assert abs(t-sum(abs(x)**6 for x in U[0]))<1e-12
    print("twirl D %d pair %.9f loop %.9f detH %.9f"%(d,a,t.real,det(*[H(.5,.5,a)]*3)))
for _ in range(400):
    q=[rng.uniform(.1,.7) for _ in range(3)]
    t=[rng.uniform(-pi,pi) for _ in range(3)]
    U=[packet(a,b,128) for a,b in zip(q,t)]
    scores,T=read(U)
    h=[H(q[i],q[j],a) for (i,j),a in zip(edges,scores)]
    assert abs(det(*h))<1e-10 and abs(T.real-law(*scores))<1e-11
    assert all(abs(v-cos(t[i]-t[j]))<1e-10 for v,(i,j) in zip(h,edges))
    assert det(*[H(q[i],q[j],twirl(q[i],q[j])) for i,j in edges])>0
    d=16
    sm,tm=read([packet(a,b,d) for a,b in zip(q,t)])
    assert max(abs(a-b) for a,b in zip(scores,sm))<=4*max(q)**d+1e-13
    assert abs(tm-T)<=6*max(q)**d+1e-13
print("400 fixed and uniform tests pass")
# Rigorous rational corner bound, conditioning on independent calibration of q.
l,h=F(49,100),F(51,100)
r=F(55,1000);e=F(4,100);tail=4*h**16
lo=F(1,3)-r-e-tail
hi=F(1,3)+r+e+tail
a=(h+1/h)/2-(1-l)**2/(2*l*lo)
b=(l+1/l)/2-(1-h)**2/(2*h*hi)
dmin=min(det(*p) for p in product((a,b),repeat=3))
assert 0<a<b<1 and dmin>0
assert max(abs(twirl(z,z)-F(1,3)) for z in (l,h))+tail < r-e
print("max pair truncation %.9f H in [%.9f, %.9f] min det %.9f"%(tail,a,b,dmin))
print("8000 per edge union bound %.9f"%(6*exp(-8000*float(e)**2/2)))
