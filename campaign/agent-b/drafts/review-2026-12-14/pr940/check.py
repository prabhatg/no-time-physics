"""Agent B replay of LAW-0443 (#940). Own code."""
import numpy as np
from math import comb
print("== 1. same 32 links, same first arrival, different mean: lazy walk that holds with probability 0.2 per tick")
p=0.2; n=32
first=n; mean=n/(1-p); var=n*p/(1-p)**2; w0=(1-p)**n
print("   first arrival %d ticks (weight %.2e), mean %.1f ticks, variance %.1f -> effective speed %.2f c"%(first,w0,mean,var,n/mean))
print("   (A's distribution: same first 32 and mean 40, variance 6.) This is Sommerfeld-Brillouin front speed versus group speed.")
print("== 2. common speed: fields obeying A phi'' = B lap(phi) have speeds^2 = eigenvalues of A^-1 B")
rng=np.random.default_rng(443)
M=rng.normal(size=(3,3)); A=M@M.T+3*np.eye(3); N=rng.normal(size=(3,3)); B=N@N.T+3*np.eye(3)
print("   generic A, B: speeds", np.round(np.sqrt(np.linalg.eigvals(np.linalg.solve(A,B)).real),4))
B2=2.0*A
print("   B = c^2 A (so A^-1 B = c^2 I): speeds", np.round(np.sqrt(np.linalg.eigvals(np.linalg.solve(A,B2)).real),4))
print("   one common speed for all fields iff A^-1 B = c^2 I (A's AB = c^2 I with A as inverse inertia)")
print("== 3. hidden continuum: extra static force")
L=3.3881458980729625e-35; r=52e-6; F=5.140997066e-31
k=F/(L/r); print("   A's 5.141e-31 at 52 um = %.4f x L/r; 2 x band density 0.2958829 x 4/3 = %.4f"%(k,2*0.2958828982*4/3))
for tol in (1e-2,1e-3):
    print("   if 52 um data hold deviations below %.0e, L < %.2e m (%.1e times the supplied grain)"%(tol,tol*r/k,tol*r/k/L))
print("   the massive continuum carries the massive-graviton trace 1/3: A's own gamma ~ 0.665 if r << L, so L must also be far below solar-system scales")
print("== 4. Higuchi bound m^2 >= 2 H^2 for massive spin-2 on de Sitter: a continuum reaching m = 0 violates it; A's gap model needs a supplied coefficient")
