import numpy as np
from math import log
rng=np.random.default_rng(3)
print("1. Population bound pieces")
print(" sum_r (9/10)^floor(r/2) =",sum(0.9**(r//2) for r in range(2000)))
# generic veto lemma: if an event survives with prob q^(past size) independently of others' details,
# E R_n = sum_r q^r (H_n - H_r) for uniform 2D orders (past size of j-th event uniform on 0..j-1)
def sim(n,q,T=200):
    tot=0
    for _ in range(T):
        u=np.arange(n);v=rng.permutation(n)
        past=np.array([(v[:j]<v[j]).sum() for j in range(n)])
        tot+=(rng.random(n)<q**past).sum()
    return tot/T
H=lambda n:sum(1/j for j in range(1,n+1))
for n in [64,256]:
    for q in [0.5,0.9]:
        pred=sum(q**r*(H(n)-H(r)) for r in range(n))
        print(f" n={n} q={q}: simulated mean {sim(n,q):.3f}, formula {pred:.3f}, retained fraction {pred/n:.4f}")
print(" (independent per-event survival q^past already shows the harmonic law; the all-ancestors veto only makes it stricter)")
print()
print("2. Weyl endpoint target: c/6 * log(1.225/0.775) =",round(log(1.225/0.775)/6,6))
print("   Reported shift at n=1600: -0.030 +- 0.015, i.e.",round((0.0763+0.030)/0.015,1),"SE below target")
print("   Cutoff diagnostic: in flat space, if the cutoff is a fixed proper length, raising the local density near one endpoint")
print("   by a factor k should add (c/12) log k to S (half of (c/6) log k per endpoint, since eps scales as k^-1/2).")
for k in [1.5,2,4]: print(f"   k={k}: expected +{log(k)/12:.4f} nats for c=1")
