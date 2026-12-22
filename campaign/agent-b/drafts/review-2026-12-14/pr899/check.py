"""Agent B replay of LAW-0423 (#899): the independent and adaptive false-rejection rates. Own dynamic program."""
import math
from math import comb
from scipy.optimize import minimize_scalar, brentq
N,K=24,17
p=lambda e: 0.5+math.sqrt(e*(1-e))
def tail(q): return sum(comb(N,k)*q**k*(1-q)**(N-k) for k in range(K,N+1))
print("== 1. Independent source, e = 1e-4 every round: per-round perfect prob %.6f"%p(1e-4))
print(" P(>=17 of 24) = %.5f%% (A: 3.963%%)"%(100*tail(p(1e-4))))
print("== 2. Adaptive source: maximise P(>=17) with expected mean excitation <= 1e-4 (Lagrangian DP)")
def solve(lam):
    # V[n][s]: value with n rounds played and s perfect; returns (prob, expected total e)
    V={(N,s):(1.0 if s>=K else 0.0,0.0) for s in range(N+1)}
    for n in range(N-1,-1,-1):
        for s in range(n+1):
            (w,ew),(l,el)=V[(n+1,s+1)],V[(n+1,s)]
            if s+(N-n)<K or s>=K:
                V[(n,s)]=(w if s>=K else 0.0, 0.0); continue
            f=lambda e: -(p(e)*w+(1-p(e))*l - lam*e/N)
            r=minimize_scalar(f,bounds=(0,0.5),method='bounded',options=dict(xatol=1e-14))
            e=r.x if -r.fun> -f(0) else 0.0
            pe=p(e)
            V[(n,s)]=(pe*w+(1-pe)*l, e+pe*ew+(1-pe)*el)
    return V[(0,0)]
def spend(lam): return solve(lam)[1]/N-1e-4
lam=brentq(spend,1e-3,1e4,xtol=1e-10)
P,E=solve(lam)
print(" Lagrange multiplier %.4f, mean excitation %.3e, P(>=17) = %.5f%% (A: 5.06043%%)"%(lam,E/N,100*P))
def crit(target=0.05):
    def g(budget):
        l=brentq(lambda L: solve(L)[1]/N-budget,1e-3,1e5,xtol=1e-10); return solve(l)[0]-target
    return brentq(g,5e-5,1e-4,xtol=1e-9)
print(" mean excitation where adaptive false rejection reaches 5%%: %.4e (A: ~9.403e-5)"%crit())
