"""Agent B checks for LAW-0383 (#809). Independent code; mpmath, sympy, numpy."""
import mpmath as mp, sympy as sp, numpy as np, itertools
mp.mp.dps=20
# 1. normalizations
print('1 zeta(3)/(64 pi^2) =',mp.nstr(mp.zeta(3)/(64*mp.pi**2),12),'; Cauchy bound sqrt(pi/24)*sqrt(pi/23040)/2 =',mp.nstr(mp.sqrt(mp.pi/24)*mp.sqrt(mp.pi/23040)/2,9),'; first SJ forecast .003806057 exceeds it:',0.003806057>float(mp.sqrt(mp.pi/24)*mp.sqrt(mp.pi/23040)/2))
# 2. curved patch: radiation era a = 1 + eta has R = 6 a''/a^3 = 0
u,eta=sp.symbols('u eta')
I=6*sp.integrate(u*(1-u)*(1+u)**4,(u,0,1)); ratio=2/sp.sqrt(I)
print('2 6*int u(1-u)a^4 =',I,'; ratio a(0)a(1)/sqrt =',sp.N(ratio,8),'; deficit %.2f%%'%(100*(1-float(ratio))),'; R =',sp.simplify(6*sp.diff(1+eta,eta,2)/(1+eta)**3))
print('2 so conformal and minimal coupling coincide here: the deficit is not a curvature-coupling choice')
# 3. finite prefix: kernels on orders with at most N events use only w_0..w_{N-2}
def kernel(R,w):
    n=len(R); A=np.zeros((n,n))
    for a in range(n):
        for b in range(n):
            if R[a,b]: A[a,b]=w[int(sum(R[a,c] and R[c,b] for c in range(n)))]
    return A
rng=np.random.default_rng(383); N=7; same=True
for t in range(200):
    x,y=rng.random(N),rng.random(N); R=(x[None,:]<x[:,None])&(y[None,:]<y[:,None])
    w1=list(rng.normal(size=N-1))+[0.0]*20; w2=w1[:N-1]+list(rng.normal(size=20))
    same&=np.allclose(kernel(R,w1),kernel(R,w2))
print('3 two weight sequences sharing w_0..w_%d give identical kernels on 200 random %d-event orders:'%(N-2,N),bool(same))
# 4. clock power statistic: F - 10.33264 Y vanishes for slope 143.50 and equals 22.078 per unit alpha drift for 99.35
for S in (143.504,99.349):
    print('4 slope %.3f: F - 10.33264*Y = %.3f per unit dln(alpha)'%(S,(-0.06-0.5*S)-10.33264*(-6.95)))
