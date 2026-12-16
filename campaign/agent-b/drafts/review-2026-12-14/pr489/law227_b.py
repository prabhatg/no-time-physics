# Agent B independent checks of LAW-0227 (#489), written from the README formulas without A's scripts.
from mpmath import mp, mpf, sqrt, log, pi, sin, cos, exp, quad, inf, ncdf, polyroots, factorial, findroot
mp.dps = 30
P = mpf('0.443923313481635'); H = mpf('0.0296930900839314')
f = lambda s: 3/((s+1)*(4*s+1)); r = lambda s: (s+1)/(16*s+1); Cf = lambda s: 1/f(s)
print("== 1. Extremal one-atom bound (closed form) ==")
for name, P0, H1 in (("exact", P, H), ("1% corner", P*mpf('0.99'), H*mpf('1.01'))):
    R = H1/P0; t = (1-R)/(16*R-1); w = P0*Cf(t); x = t/(w-1)
    print(f"{name}: s={t}, W={w}, zero Q={x}, k={sqrt(x)}, residue -w/(w-1)={-w/(w-1)}")
print("== 2. Third paired momentum and an earlier-crossing counterexample ==")
S = [64,0,84,0,2]; D = [0,64,0,11,0]; xs = [mpf('0.5'),1,2,4,8]; Bst = 8*log(2)/3
def a(n): return (-1)**n*factorial(n)**2*sum((S[i]+(2*n+1)*D[i])*xs[i]**(1-n) for i in range(5))/(factorial(2*n+1)*n*(n-1)*(2*n+3))
def A(Q): return sum(a(n)*Q**n for n in range(2,150))
Q = mpf(1)/64
p125 = (A(4*Q)-4*A(Q))/Bst
t = (1-H/P)/(16*H/P-1); w = P*Cf(t)
atom125 = w*12*Q**2/((t+Q)*(t+4*Q))
print("five-mass p(.125)", p125, " atom", atom125, " relative", atom125/p125-1)
# two atoms s=.01 and 1000 matching P and H
s1, s2 = mpf('0.01'), mpf(1000)
K = lambda s, Q: 12*Q**2/((s+Q)*(s+4*Q))
M = [[K(s1,mpf('0.25')), K(s2,mpf('0.25'))], [K(s1,mpf(1)/16), K(s2,mpf(1)/16)]]
det = M[0][0]*M[1][1]-M[0][1]*M[1][0]
w1 = (P*M[1][1]-M[0][1]*H)/det; w2 = (M[0][0]*H-M[1][0]*P)/det
X = lambda Q: 1 - w1*Q/(s1+Q) - w2*Q/(s2+Q)
print("two-atom weights", w1, w2, " X(1/16)", X(mpf(1)/16))
print("== 3. Matter-response atom: zeros of the inverse with c1=0 ==")
s = t; C = w/s
print("C", C, " zeros of C Q^2 + Q + s:", polyroots([C, 1, s]))
print("== 4. Finite pulse, k=.5, T=2 ==")
k = mpf('0.5'); T = mpf(2)
fp = lambda u: sin(pi*u/T)**4
def y(t, om):  # retarded oscillator y''+om^2 y=f, zero prior data
    up = min(t, T)
    return quad(lambda u: sin(om*(t-u))*fp(u), [0, up/2, up])/om
om = sqrt(s+k**2)
print("atom R(3) = C s^2 y(3) =", C*s**2*y(mpf(3), om), " (A: 155.681)")
Qf1 = -pi**2 + k**2
print("atom mid-pulse R(1), c1=0 =", 1 + C*((Qf1 - s)*1 + s**2*y(mpf(1), om)), " (A: -102.4078); slope sensitivity Qf =", Qf1)
print("shift from c1 = -W/s:", -(w/s)*Qf1, " (A: about 82.90)")
# continuum: R(t) = int_2^inf rho(s) s^2 y_s(t) ds after the pulse, rho = H(s)/(30 B s)
def Hs(sv):
    tot = mpf(0)
    for i in range(5):
        b2 = 1-4*xs[i]/sv
        if b2 <= 0: continue
        b = sqrt(b2)
        tot += S[i]*b**5 + D[i]*b**3*(5-2*b2)
    return tot
# closed form for y after the pulse via the pulse transform: y(t)=Im[e^{i om t} F(om)]/om, F=int_0^T e^{-i om u} f du
def Fhat(om):
    a1 = 2*pi/T
    def ce(c):   # int_0^T cos(c u) e^{-i om u} du
        g = lambda q: (exp(-1j*q*T)-1)/(-1j*q) if q != 0 else T
        return (g(om-c)+g(om+c))/2
    return mpf(3)/8*ce(0) - ce(a1)/2 + ce(2*a1)/8
def yafter(t, om): return (exp(1j*om*t)*Fhat(om)).imag/om
mp.dps = 20
print("check closed form vs quadrature at the atom:", yafter(mpf(3), om), y(mpf(3), om))
integrand = lambda sv: Hs(sv)/(30*Bst*sv)*sv**2*yafter(mpf(3), sqrt(sv+k**2))
pts = [2, 4, 8, 16, 32] + [32*mpf(2)**j for j in range(1, 19)]
cont = quad(integrand, pts, maxdegree=8)
print("continuum R(3) =", cont, " (A: 4.46822); integrated up to s =", pts[-1])
mp.dps = 30
print("== 5. Vacuum barrier by Brownian reflection ==")
y0 = mpf('0.7210138631'); Ctot = y0/mpf('0.685')
for rr in (1, mpf('0.85'), mpf('0.5')):
    m = rr*(Ctot-y0); c = y0+m
    end = ncdf(-(m+c)); tilt = exp(-2*c*m)*ncdf(c-m)
    print(f"r={rr}: endpoint {end}, reflection term {tilt}, crossing by doubling {end+tilt}, infinite-horizon exp(-2cm) {exp(-2*c*m)}")
print("== 6. Anomaly coefficients for the chiral family (units 6Y) ==")
import sympy as sp
n, x = sp.symbols('n x')
cubic = sp.expand(2*n*x**3 + n*(-x-3)**3 + n*(-x+3)**3 + 2*(-3)**3 + 6**3)
grav = sp.expand(2*n*x + n*(-x-3) + n*(-x+3) + 2*(-3) + 6)
print("cubic", sp.factor(cubic), " grav", grav, " weak mixed", sp.factor(n*x + (-3)), " colour", sp.expand(2*x + (-x-3) + (-x+3)))
