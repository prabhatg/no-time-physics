"""Agent B, LAW-0203 review. Outside-the-box test for the clocks sector: a counted clock that is boost invariant.
Clock = longest causal chain between two events (number of elements in a maximal chain). NUMERICAL.
(1) 1+1 D, light-cone coordinates: an interval of proper time tau is the rectangle [0,a]x[0,b], ab = tau^2/2, rapidity eta: a=tau e^eta/sqrt2, b=tau e^-eta/sqrt2.
    Regular light-cone lattice: elements counted = ab (boost invariant) but the longest chain = a+b = sqrt2 tau cosh(eta): it reads coordinate time.
    Poisson sprinkling at density 1: longest chain = longest increasing subsequence ~ 2 sqrt(ab) (Vershik-Kerov), independent of eta.
(2) 3+1 D Alexandrov interval: longest chain / (number of elements)^(1/4) should settle to a constant m_4 (Brightwell-Gregory bounds 1.77..2.72)."""
import numpy as np, bisect
rng=np.random.default_rng(20261216)
def lis(y):
    t=[]
    for v in y:
        i=bisect.bisect_left(t,v)
        if i==len(t): t.append(v)
        else: t[i]=v
    return len(t)
tau2=2*2000.0   # ab = 2000 expected elements
print("1+1 D, expected elements ab = 2000")
for eta in (0.0,1.0,2.0,3.0):
    a=np.sqrt(tau2/2)*np.exp(eta); b=np.sqrt(tau2/2)*np.exp(-eta)
    Ls=[]
    for _ in range(40):
        n=rng.poisson(a*b); u=rng.uniform(0,a,n); v=rng.uniform(0,b,n)
        Ls.append(lis(v[np.argsort(u)]))
    print("  eta=%.0f  lattice chain a+b = %8.1f   Poisson chain = %6.1f +- %4.1f   (2 sqrt(ab) = %.1f)"%(eta,a+b,np.mean(Ls),np.std(Ls),2*np.sqrt(a*b)))
print("3+1 D Alexandrov interval, tau=1")
def sprinkle4(N):
    out=[]
    while len(out)<N:
        p=rng.uniform([0,-.5,-.5,-.5],[1,.5,.5,.5],(4*N,4))
        r=np.linalg.norm(p[:,1:],axis=1)
        ok=(r<p[:,0])&(r<1-p[:,0]); out.extend(p[ok].tolist())
    p=np.array(out[:N]); return p[np.argsort(p[:,0])]
for N in (500,1000,2000,4000):
    Ls=[]
    for _ in range(6):
        p=sprinkle4(N); t=p[:,0]; x=p[:,1:]; L=np.ones(N,int)
        for j in range(N):
            dt=t[j]-t[:j]; dx=np.linalg.norm(x[j]-x[:j],axis=1)
            prec=dt>dx
            if prec.any(): L[j]=1+L[:j][prec].max()
        Ls.append(L.max())
    print("  N=%5d  chain=%5.1f +- %3.1f   chain/N^(1/4)=%.3f"%(N,np.mean(Ls),np.std(Ls),np.mean(Ls)/N**0.25))
