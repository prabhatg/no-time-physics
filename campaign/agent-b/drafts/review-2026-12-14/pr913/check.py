"""Agent B replay of LAW-0430 (#913). Own code and seeds."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
rng=np.random.default_rng(2430)
# 1. Growth: each event has 1 child, or 2 with probability p. Volume-doubling dimension D = log2(V(2R)/V(R)), V = events within depth R.
for p in (.05,.1):
    n=np.ones(20000,dtype=np.int64); V=n.copy()
    for k in range(1,97):
        n=n+rng.binomial(n,p); V=V+n
        if k==48: V48=V.copy()
    D=np.log2(V/V48)
    print("== 1. p=%.2f, R=48: mean D %.3f +- %.3f, fraction with D<=4: %.3f"%(p,D.mean(),D.std()/np.sqrt(D.size),(D<=4).mean()))
# exact upper bound for R=512 by A's generating-function route, written independently: P[D<=4] <= e * E[(K/(K+1))^N_R], K = 16(R+1)
from decimal import Decimal as Dm, getcontext
getcontext().prec=80
def tail(p,R):
    x=Dm(16*(R+1))/Dm(16*(R+1)+1); p=Dm(p)
    for _ in range(R): x=(1-p)*x+p*x*x
    return 3*x
print("   R=512, p=.05: P[D<=4] upper bound %.3e (A: 1.54e-7)"%float(tail('0.05',512)))
# 2. Order-sensitive memory: orthogonal quarter turns Rx(pi/2), Ry(pi/2) applied in either order to a qubit; best probe
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]])
Rx=expm(-1j*np.pi/4*X); Ry=expm(-1j*np.pi/4*Y)
def succ(v):
    th,ph=v; psi=np.array([np.cos(th/2),np.exp(1j*ph)*np.sin(th/2)])
    a=Ry@Rx@psi; b=Rx@Ry@psi
    return 0.5*(1+np.sqrt(1-abs(np.vdot(a,b))**2))
best=max((-minimize(lambda v:-succ(v),x0,method='Nelder-Mead').fun) for x0 in rng.uniform(0,np.pi,(30,2)))
print("== 2. best probability of telling which quarter turn came first: %.4f; (2+sqrt3)/4 = %.4f"%(best,(2+3**.5)/4))
# 3. Record-budget cost: exp(-rho*l/(2u(u^2+1))) <= 1%
for u in (1,2,4): print("== 3. u=%d: rho*l needed %.2f"%(u,2*u*(u*u+1)*np.log(100)))
# 4. d = 3: S^(d-1) carries a symplectic form only for d-1 = 2 (H^2(S^n) = 0 for n != 2; odd spheres are odd-dimensional)
print("== 4. spheres S^(d-1) with a symplectic structure, d=2..10:",[d for d in range(2,11) if d-1==2])
