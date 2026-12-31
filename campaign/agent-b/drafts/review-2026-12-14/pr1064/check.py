# Agent B check of LAW-0502 (#1064)
import numpy as np, math
from scipy.stats import binom
print(f"1. Gap rule H in the deep Rb lattice: 5.002 cells predicted vs 0.948 +- 0.101 measured: z = {(5.002231-0.94770)/0.10143:.1f}")
# 2. A's classification rule: 59 trials, motion if <= 42 '+' outcomes; p+ <= .524990 (translation), >= .899500 (memory)
n,k=59,42
print(f"2. exact binomial errors: translation called memory {binom.sf(k,n,0.524990):.2e}; memory called motion {binom.cdf(k,n,0.8995):.2e}")
print(f"   Hoeffding bounds: {math.exp(-2*n*((k+0.5)/n-0.524990)**2):.4f}, {math.exp(-2*n*(0.8995-(k+0.5)/n)**2):.4f}")
# 3. Generalized eigenvalues of two response matrices are invariant under a common change of basis, but not under species-specific gains
rng=np.random.default_rng(1)
A=rng.normal(size=(3,3)); M1=A@A.T+3*np.eye(3); B=rng.normal(size=(3,3)); M2=B@B.T+3*np.eye(3)
P=rng.normal(size=(3,3))
ev=lambda X,Y: np.sort(np.linalg.eigvals(np.linalg.solve(X,Y)).real)
print("3. eigenvalues", np.round(ev(M1,M2),6), "after common basis change", np.round(ev(P.T@M1@P,P.T@M2@P),6))
G=np.diag([1.0,1.3,0.8])
print("   identical matrices give", np.round(ev(M1,M1),6), "; with a species gain on one", np.round(ev(M1,G@M1@G),4))
print("   a single overall scale s gives all eigenvalues equal to s:", np.round(ev(M1,2.5*M1),6))
