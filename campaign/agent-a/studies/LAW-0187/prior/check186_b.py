# Agent B independent checks of LAW-0186 (written without A's scripts)
import math, numpy as np
from fractions import Fraction as Fr
from scipy.integrate import quad, dblquad
print("1. Negative physical minor in the shortest-path gauging")
f=lambda c: Fr(2,3)+Fr(c,3)          # one-axis weight 2/3 + cos(p)/3 with cos = +-1
# P(A,B) = int_0^1 prod_i [(1-u) f_i(A) + u f_i(B)] du, exact by polynomial integration
import sympy as sp
u=sp.symbols('u')
def P(cA,cB): return sp.integrate(sp.prod([(1-u)*sp.Rational(2,3)+(1-u)*sp.Rational(a,3)+u*sp.Rational(2,3)+u*sp.Rational(b,3) for a,b in zip(cA,cB)]),(u,0,1))
A=(-1,1,1); B=(1,-1,1)
print(f"   P(A,A) = {P(A,A)}, P(B,B) = {P(B,B)}, P(A,B) = {P(A,B)}  (A: 1/3, 1/3, 11/27)")
h=.25; R=128; r=2*h*R*R
for beta in [8]:
    print(f"   per-site log lower bound at R=128, beta=8 with log12 -> 3: {r*(.96*11/27-1/3)-48*beta-3:.4f}  (A: 86.3155)")
# General one-axis obstruction: mixed = (A+B)/2 vs geometric sqrt(AB); with radii R sqrt(B), R sqrt(A)
for Av,Bv in [(1.0,.9),(1.0,.999)]:
    diag=Av*Bv; off=math.sqrt(Av*Bv)*(Av+Bv)/2
    print(f"   A={Av}, B={Bv}: off-diagonal exponent / diagonal = {off/diag:.9f} > 1, so the 2x2 minor turns negative at large R")
print("\n2. Face-center construction reproduces the improved scalar symbol")
rng=np.random.default_rng(0)
worst=0
for _ in range(1000):
    x=rng.uniform(0,4,4)
    lhs=sum(np.prod([(2/3) if i in S else (1/3) for i in range(4)])*np.prod([1-x[i]/4 for i in S])
            for k in range(5) for S in __import__('itertools').combinations(range(4),k))
    worst=max(worst,abs(lhs-np.prod(1-x/6)))
print(f"   max |sum_S p_S prod(1-x/4) - prod(1-x/6)| over 1000 random points: {worst:.2e}")
print("\n3. The 35% amplitude gap in the retarded control is finite density")
V=2*math.pi/3
def I(N):
    rho=N/V; a=math.sqrt(rho/6)/(2*math.pi)
    g=lambda r,t: 4*math.pi*r*r*math.exp(-rho*math.pi*(t*t-r*r)**2/24)
    return a*dblquad(g,0,.5,lambda t:0,lambda t:t,epsabs=1e-12,epsrel=1e-9)[0]
prev=None
print("      N        integral    deficit vs .125   deficit ratio per x4 in N")
for N in [128,512,2048,8192,32768,131072,524288,2**21,2**23]:
    v=I(N); d=.125-v
    print(f"   {N:8d}    {v:.5f}     {d:.5f}         {'' if prev is None else f'{d/prev:.3f}'}")
    prev=d
print("   A's quadrature: .03149, .05503, .07979 at 128, 512, 2048.")
print("   The deficit ratio per fourfold N drifts down toward about 0.5, so the deficit falls roughly like N^-1/2 (slowly at first);")
print("   so the direct-link normalization is right and the gap closes in the continuum limit, slowly.")
