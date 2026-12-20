"""Equal-lapse array, arbitrary flat trajectory rank and untagged sign audit."""
import numpy as np
import math,itertools
from flint import fmpz_mat,arb,ctx
from bounds import branches
ctx.prec=128
for a,b in branches:
    H=2*math.sqrt((float(a)+float(b))/2)
    R=.8/H;r=.6/H
    q=8*r*r/3
    lag=2*R*math.asinh(math.sqrt(q)/(2*R))
    ratio=math.exp(-2*math.pi*.2*R)
    # Inverse receives a thermal ratio, gap and one-way equivalent return lag.
    radius=-math.log(ratio)/(2*math.pi*.2)
    d=2*radius*math.sinh(lag/(2*radius))
    h=1/math.sqrt(radius**2+3*d**2/8)
    assert abs(h/H-1)<1e-10
    print("H R halfEcho ratio chord recoveredH",*['%.9f'%x for x in [H,R,lag,ratio,d,h]])
# Independent lag perturbations: dimensionless D^2 in units of nominal squared chord.
w=(arb(6).sqrt()/4).asinh()
a=((w*arb('.99')).sinh()/w.sinh())**2
b=((w*arb('1.01')).sinh()/w.sinh())**2
q=a.union(b);p=(q+q-q)/2
det=q**3+2*p**3-3*q*p**2
assert det>0
print('relative squared sides',q.str(9),'Gram determinant interval',det.lower().str(8),det.upper().str(8))
def determinants():
    choices=[(i,j) for i in range(6) for j in range(i) if i in (1,2,3) or j in (1,2,3)]
    assert len(choices)==12
    for word in itertools.product([1,-1],repeat=12):
        D=np.zeros((6,6),dtype=int)
        for (i,j),b in zip(choices,word):D[i,j]=D[j,i]=b*(6 if i<=3 else 4)
        D[0,4]=D[4,0]=D[0,5]=D[5,0]=-2
        D[4,5]=D[5,4]=-9
        G=D[1:,:1]+D[:1,1:]-D[1:,1:]
        det=int(fmpz_mat(G.tolist()).det())
        if all(x==1 for x in word):
            print('signed determinant',det)
            assert det==-7776
            M=fmpz_mat(D.tolist())
            # Test the exact inverse quadratic form on the four-dimensional gain subspace.
            U=fmpz_mat([[int(j==k) for j in range(4)] for k in [0,1,2,3,0,0]])
            assert U.transpose()*M.inv()*U*150==fmpz_mat([[7-25*int(j==k) for j in range(4)] for k in range(4)])
        if det:yield 'rank';continue
        P=4*G[:4,:4]+G[:4,4:]*G[4:,:4]
        if min(P.diagonal())<0:yield 'norm';continue
        if any(P[i,i]*P[j,j]<P[i,j]**2 for i,j in itertools.combinations(range(4),2)):
            yield 'minor';continue
        yield 'unknown'
from collections import Counter
counts=Counter(determinants())
print('untagged',sorted(counts.items()))
assert counts['unknown']==0
# Flat rival with free gains. Tetrahedron vertices in units H=1.
N=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/math.sqrt(3)
m=-N[0];u=1-.6*N@m
err=0
for i,j in itertools.product(range(4),repeat=2):
    for t in [0,.1,math.log(2),-1.5,2.]:
        def flat(i,t):
            a=.6*(N[i]-m*(N[i]@m))
            return np.r_[.8*math.sinh(t),a,.8*math.cosh(t)]/u[i]
        v=flat(i,t)-flat(j,0)
        q=.36*sum((N[i]-N[j])**2)-1.28*(math.cosh(t)-1)
        err=max(err,abs(u[i]*u[j]*(v[1:]@v[1:]-v[0]**2)-q))
assert err<1e-10
print("flat conformal factors",*["%.3f"%a for a in u],"pass")
# Four static points on an equatorial circle: exact planar control at all offsets.
for k in range(4):
    p=np.array([math.sin(k*math.pi/2),math.cos(k*math.pi/2)])
    assert abs(.36*np.sum((p-[0,1])**2)-.72*(1-math.cos(k*math.pi/2)))<1e-12
print("square control passes")
