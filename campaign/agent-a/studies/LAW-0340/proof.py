"""Two independent evaluations of the mean inverse with fixed comparable endpoints."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial,comb,exp
import random

# Use divided powers s^n/n!^2 for the mean, s = rho * rectangle area.
def series(e,a,N):
    C=[];G=[];F=[]
    for n in range(N+1):
        C.append(2*e/(1+a)*(-e)**n*comb(n+2,2)*factorial(n))
        G.append(C[n]+sum(C[k]*G[n-1-k] for k in range(n)))
        F.append(sum(comb(n,k)*G[k]/factorial(k) for k in range(n+1)))
    return G,F

def edges(e,a,N):
    q=1-e
    return [2*e/(1+a)*q**k*(1-2*k*e/q+comb(k,2)*(e/q)**2) for k in range(N+1)]

def solve(p,c):
    # common denominator permits exact integer recursions even for the long chains
    from math import lcm
    D=lcm(*(q.denominator for q in c[:len(p)+1]))
    A=[int(x*D) for x in c[:len(p)+1]]
    powers=[D**i for i in range(len(p)+2)]
    P=(-1,)+p+(len(p),)
    V=[1]
    for j,y in enumerate(P[1:],1):
        v=0
        for i in range(j):
            if P[i]<y:
                k=sum(P[i]<x<y for x in P[i+1:j])
                v+=A[k]*V[i]*powers[j-i-1]
        V.append(v)
    return Q(V[-1],powers[-1])

for e in (Q(1,2),Q(1,4),Q(1,16)):
    for a in (Q(0),Q(1,4),Q(1)):
        G,F=series(e,a,7)
        c=edges(e,a,7)
        for n in range(8):
            direct=sum(solve(p,c) for p in permutations(range(n)))/factorial(n)
            assert direct==F[n]
            if n==1:assert direct!=c[1]
        print('epsilon',e,'m^2/r',a,'all n=0..7 match. n=7 mean',F[-1])

# Conditional Poisson mixing and residual on a unit rectangle at intensity 1/2.
e=Q(1,4);a=Q(1,4);b=float(e*(1+a));lam=.5
G,F=series(e,a,30)
A=[float(x)/factorial(i)**2 for i,x in enumerate(G)]
def g(t):
    v=0.
    for x in A[::-1]:v=v*t+x
    return v
c=list(map(float,edges(e,a,100)))
assert abs(g(lam)-exp(-lam)*sum(lam**n/factorial(n)*float(x) for n,x in enumerate(F)))<1e-13
print('g(1/2) and scaled mean', '%.11g %.11g'%(g(lam),g(lam)/b))

# Exploratory independent Monte Carlo using the true conditional counts.
rng=random.Random(340917)
scores=[]
for trial in range(32768):
    t=0.;pts=[]
    while True:
        t+=rng.expovariate(lam)
        if t>=1:break
        pts.append((t,rng.random()))
    y0=g(lam)
    d=y0-c[len(pts)]
    # wrong rival counts every point in the entire interval, not the subinterval
    rival=d
    for u,v in pts:
        k=sum(s<u and t<v for s,t in pts)
        x=g(lam*(1-u)*(1-v))
        d-=c[k]*x
        rival-=c[len(pts)]*x
    scores.append((d/b,rival/b))
for i,key in enumerate(['correct','wrongInterval']):
    z=[p[i] for p in scores]
    N=len(z)
    mean=sum(z)/N
    ms=sum(x*x for x in z)/N
    err=((ms-mean*mean)/(N-1))**.5
    print(key,'mean se mean_square z','%.9g %.8g %.8g %.6g'%(mean,err,ms,mean/err))
    assert (abs(mean)<4*err)==(i==0)
