"""Agent B replay of LAW-0435 (#923). Own code."""
import numpy as np
from math import comb, exp, sqrt
# 1. The visibility law is the Bhattacharyya coefficient of the controller's charge distribution and its shifted copy.
#    Controller: n qubits in |+>, charge = number of ones ~ Binomial(n,1/2). Shift by k units.
def bc(n,k):
    p=[comb(n,m)/2**n for m in range(n+1)]
    return sum(sqrt(p[m]*p[m-k]) for m in range(k,n+1))
for n,k in [(4,2),(16,4),(64,8),(256,16),(1024,32)]:
    print("== 1. n=%4d copies, shift k=%2d: overlap %.10f; Gaussian law exp(-k^2/(2n)) = %.10f"%(n,k,bc(n,k),exp(-k*k/(2*n))))
print("   A's capacity.log: .5561862178 ... .6064810893 (same numbers)")
# 2. Multivariate form: for equal-covariance Gaussians the Bhattacharyya coefficient is exp(-d^T C^-1 d / 8) (Mahalanobis distance)
rng=np.random.default_rng(2435)
A=rng.normal(size=(3,3)); C=A@A.T+np.eye(3); d=rng.normal(size=3)
X=rng.multivariate_normal(np.zeros(3),C,400000)
from scipy.stats import multivariate_normal as mvn
p=mvn(np.zeros(3),C); q=mvn(d,C)
mc=np.mean(np.sqrt(q.pdf(X)/p.pdf(X)))
print("== 2. 3D Gaussian check: Monte Carlo overlap %.4f vs exp(-D^2/8) = %.4f"%(mc,exp(-d@np.linalg.solve(C,d)/8)))
# 3. Exchange of two internal marks: exp(-i theta SWAP) is a full swap at theta = pi/2 (action pi/2, endpoint independent)
SW=np.eye(4)[[0,2,1,3]]
from scipy.linalg import expm
U=expm(-1j*np.pi/2*SW)
print("== 3. exp(-i pi/2 SWAP) equals SWAP up to a phase:",np.allclose(U/U[0,0],SW))
