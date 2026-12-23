"""Agent B replay of LAW-0448 (#950). Own code."""
import numpy as np
from math import asin, sqrt
rng=np.random.default_rng(448)
print("== 1. free-streaming packets: W_n = sum E_i |x_i - X|^2 about the centre of energy; second difference = 2 sum E_i |v_i - V|^2")
for trial in range(3):
    n=6; E=rng.uniform(0.5,2,n); v=rng.choice([-1,0,1],size=(n,3)); x0=rng.integers(-3,4,size=(n,3)).astype(float)
    W=[]
    for t in range(12):
        x=x0+t*v; X=(E[:,None]*x).sum(0)/E.sum(); W.append((E*((x-X)**2).sum(1)).sum())
    d2=np.diff(W,2); V=(E[:,None]*v).sum(0)/E.sum()
    print("   trial %d: second differences %s ; 2 sum E|v-V|^2 = %.6f"%(trial,np.round(np.unique(np.round(d2,9)),6),2*(E*((v-V)**2).sum(1)).sum()))
print("   any relative motion makes W grow without bound: a bound, periodic clock needs negative stress (tension)")
print("   this is the Lagrange-Jacobi identity; for static bodies it is von Laue's theorem (integrated stress = 0), i.e. Poincare stresses")
print("== 2. E=2, P=0 sample: A's W_n = 0,4,16,...,400 = 4 n^2 -> second difference %d"%(np.diff([4*k*k for k in range(11)],2)[0]))
print("== 3. reciprocal coupling: M = [[1,g],[g,1]], K = 2I, g = 0.2")
g=0.2; M=np.array([[1,g],[g,1.0]]); K=2*np.eye(2)
lam=sorted(np.linalg.eigvals(np.linalg.solve(M,K)).real)
print("   eigenvalues of M^-1 K:", np.round(lam,7), "(A: 1.6666667, 2.5)")
print("   phase rates 2 arcsin(sqrt(lambda)/2):", [round(2*asin(sqrt(l)/2),7) for l in lam], "(A: 1.4033482, 1.8234766)")
print("   this is ordinary coupled-mode beating with off-diagonal inertia: the bench tests the model's algebra, not new physics")
