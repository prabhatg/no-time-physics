from collections import defaultdict
from fractions import Fraction as F
from math import log,pi,exp,sqrt
from itertools import product
from flint import arb as A, ctx
import numpy as np
from scipy.special import exp1
from scipy.optimize import brentq
import z3
ctx.prec=160
def conv(a,b):
    x=[0]*(len(a)+len(b)-1)
    for j,c in enumerate(a):
        for k,d in enumerate(b):
            x[j+k]+=c*d
    return x
a=[1,2,1,-2,-1,-2,-1]
b=[1,-2,-2,1,-1,-2,2]
x=conv(a,b)
y=conv(a,b[::-1])
assert conv(x,x[::-1])==conv(y,y[::-1])
def exact(n):
    return A(n.numerator)/n.denominator
def entropy(prob):
    assert sum(prob)==1
    return -sum(exact(v)*exact(v).log() for v in prob if v)
def run(c,cycle):
    # n1 on a single branch-pair diamond or n1,n2,n3 on triangle
    state=defaultdict(F)
    links=4 if not cycle else 9
    avg=[F(0)]*links
    cov=[F(0)]*(links*links)
    for v in product(range(-6,7),repeat=3 if cycle else 1):
        p=F(1)
        for i in v:p*=F(c[6+i]**2,228)
        if not p:continue
        q=tuple(u-v[j-1] for j,u in enumerate(v)) if cycle else (v[0],-v[0])
        assert sum(q)==0
        state[q]+=p
        z=v+tuple(-i for i in v)+q
        for j,r in enumerate(z):
            avg[j]+=r*p
            for k,t in enumerate(z):cov[j*links+k]+=r*t*p
    assert all(i==0 for i in avg)
    P=list(state.values())
    h=entropy(P)
    print('triangle' if cycle else 'diamond',len(P),'p0',state[(0,)*len(q)],'purity',sum(u*u for u in P))
    print('entropy',h.str(13),'W proxy',(2+12*h/len(q)).str(13),'mismatch',(6+12*h/len(q)).str(13))
    return cov,h
print('Laurent x y',x,y)
print('autocorrelation',conv(x,x[::-1])[12:])
for r in (False,True):
    c,S=run(x,r);d,T=run(y,r)
    assert c==d and abs(S-T)>A('.001')
    print('Sx-Sy',(S-T).str(13))
# Pointwise conditional entropy of lattice fluxes, path and cycle
for s in [.5,1.,2.,4.]:
    n=range(-int(8*s),int(8*s)+1)
    p=np.array([exp(-x*x/(2*s*s)) for x in n]);p/=p.sum()
    path=-2*(p@np.log(p))
    tri=defaultdict(float)
    for i,j,k in product(range(len(n)),repeat=3):
        tri[i-k,j-i]+=p[i]*p[j]*p[k]
    cycle=-sum(v*log(v) for v in tri.values())
    asym=1+log(2*pi*s*s)
    print('sigma path cycle, residual relative to asymptotic','%.1f %.10f %.10f %.9g %.9g'%(s,path,cycle,path-asym,cycle-asym-log(3)/2))
print('box inverse spacing, count density, signed density, W, pass, adjusted time, adjusted signed density')
for box in [16,32,64]:
    for r in [1,2,4,8]:
        n=box*r
        z=4*r*r*np.sin(np.arange(n)*(pi/n))**2
        spec=np.add.outer(z,z).ravel()[1:]
        def count(t):return np.exp(-t*spec).sum()/(box**2)
        def contact(t):return -exp1(t*spec).sum()/(2*box**2)
        s0=1/(4*pi)
        C=count(s0);H=contact(s0)
        adj='impossible'
        if r>1:
            t=brentq(lambda t:count(t)-1,0,1)
            adj='%.8f %.8f'%(t,contact(t))
        print(box,r,'%.8f %.8f %.8f'%(C,H,2+12*H),abs(C-1)<.01 and abs(H+.5)<.005,adj)
def test(name,*hs,sat=False):
    t=z3.SolverFor('QF_NRA')
    t.add(*hs)
    ans=t.check();print(name,ans)
    assert ans==(z3.sat if sat else z3.unsat)
A,B,C,D,Q,R,S,T,U,V=z3.Reals('A B C D Q R S T U V')
test('Gauss triangle',Q==A-C,R==B-A,S==C-B,Q+R+S!=0)
test('triangle cofactor',(A+B)*(B+C)-B*B!=A*B+B*C+A*C)
test('edge positivity',A>0,B>=0,Q==2+12*B/A,Q<2)
test('contact error',A>0,B>=0,Q==2+12*B/A,Q+4<6)
test('heat contact equivalence',A>0,2-6*B/A==-4,B!=A)
test('cycle ambiguity',A-C==D-V,B-A==U-D,C-B==V-U,A!=D,sat=True)
test('cycle common shift',A-C==D-V,B-A==U-D,C-B==V-U,z3.Or(A-D!=B-U,A-D!=C-V))
test('arbitrary measure',A>0,B>0,2+12*(B-C)/A==-4,sat=True)
# Exploratory Jensen bound on all spectra with one site per area unit.
from flint import arb as A
def mean(x):return (-x.log()).expint(1)
assert mean(A(99)/100)>4
print('Jensen D=.99, signed ceiling',(-mean(A(99)/100)/2).str(13))
lo=0;hi=10**12
while hi-lo>1:
    mid=(hi+lo)//2
    if mean(A(mid)/10**12)<1:lo=mid
    else:hi=mid
assert mean(A(lo)/10**12)<1 and mean(A(hi)/10**12)>1
print('exact-contact count ceiling times 1e12 in',lo,hi)
