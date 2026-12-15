# C2: Which dimension does an order "see"? Myrheim-Meyer ordering fraction for a causal interval:
#   r(d) = Gamma(d+1) Gamma(d/2) / (2 Gamma(3d/2))   (fraction of pairs that are related)
# Compare Poisson sprinklings of Minkowski intervals (d=2,4) with products of d chains (orthant order).
import numpy as np, math
from scipy.optimize import brentq
rng=np.random.default_rng(7)
r=lambda d: math.gamma(d+1)*math.gamma(d/2)/(2*math.gamma(1.5*d))
for d in [2,3,4]: print(f"r({d}) = {r(d):.5f}")
def sprinkle_interval(d,N):
    pts=[]
    while len(pts)<N:
        t=rng.uniform(-1,1); x=rng.uniform(-1,1,d-1)
        if np.linalg.norm(x)<1-abs(t): pts.append(np.r_[t,x])
    return np.array(pts)
def frac_minkowski(P):
    t=P[:,0]; X=P[:,1:]
    dt=t[:,None]-t[None,:]; dx=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=2)
    rel=(np.abs(dt)>dx); n=len(P)
    return (rel.sum()/2)/(n*(n-1)/2)
def frac_orthant(d,N):
    P=rng.uniform(0,1,(N,d))
    le=np.all(P[:,None,:]<P[None,:,:],axis=2)
    return le.sum()/(N*(N-1)/2)
print("\nSprinklings (N=1500, 4 trials):")
for d in [2,4]:
    fs=[frac_minkowski(sprinkle_interval(d,1500)) for _ in range(4)]
    print(f"  d={d}: ordering fraction {np.mean(fs):.4f} +- {np.std(fs):.4f}  (theory {r(d):.4f})")
print("\nProducts of d chains (continuum limit 2/2^d), measured, and the dimension an observer would infer:")
for d in [2,3,4]:
    fs=[frac_orthant(d,1500) for _ in range(4)]
    f=np.mean(fs); dhat=brentq(lambda x: r(x)-f,1.01,12)
    print(f"  {d} chains: fraction {f:.4f} (exact limit {2/2**d:.4f})  inferred Myrheim-Meyer dimension {dhat:.3f}")
print("\nReading: two chains are indistinguishable from 1+1 Minkowski by this count (both 1/2).")
print("Four chains look like a %.2f-dimensional spacetime, not 4: the orthant cone is not a round light cone," % brentq(lambda x: r(x)-1/8,1.01,12))
print("and the defect is visible from counting alone, before any field is put on the order.")
