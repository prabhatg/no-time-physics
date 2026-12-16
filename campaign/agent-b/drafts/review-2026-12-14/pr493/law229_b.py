# Agent B independent checks of LAW-0229 (#493), written from action.md, force.md and coherence.md.
import sympy as sp
from mpmath import mp, mpf, sqrt, log, quad, inf
mp.dps = 30
s0 = mpf('13.2910390806844'); w0 = mpf('8.6179417323')
print("== 1. Bare matter instability ==")
g2 = s0
print("g^2 w =", g2*w0, " zero at q = s/(g^2 w - 1) =", s0/(g2*w0-1), " (A: .1170589674)")
print("stability threshold |g| = 1/sqrt(w) =", 1/sqrt(w0), " (A: .340642)")
print("== 2. Dressed versus parent residue ratios g^2/s ==")
print([float(s0/s) for s in (2,4,8,16,32)], " best common tolerance (r-1)/(r+1), r=16:", 15/17)
print("== 3. Window identity: filtered mixed / averaged record should equal g ==")
g = sqrt(s0)
print("g =", g, " atom 534.0500/146.4881 =", mpf('534.0500')/mpf('146.4881'), " five-mass 16.28761/4.46764 =", mpf('16.28761')/mpf('4.46764'))
print("== 4. Four-reading identity (exact, sympy) ==")
s, c1, k = sp.symbols('s c1 k', positive=True)
X = lambda q: 1 + c1*q + q**2/(s+q)          # one unit atom of dressed weight dw
p = lambda kk: X(4*kk**2) - 4*X(kk**2) + 3
P, H, J3 = p(sp.Rational(1,2)), p(sp.Rational(1,4)), p(sp.Rational(1,8))
C3 = 1/(s+sp.Rational(1,64))
E = (-P + 332*H - 20176*J3)/2835 + C3/64
print("E - 1/[(1+s)(1+4s)(1+16s)(1+64s)] =", sp.simplify(E - 1/((1+s)*(1+4*s)*(1+16*s)*(1+64*s))))
print("== 5. Hidden light state w=1, s=1e-8 ==")
B = 8*log(2)/3
S = [64,0,84,0,2]; D = [0,64,0,11,0]; xs = [mpf('0.5'),1,2,4,8]
def dnu(sv):
    t = mpf(0)
    for i in range(5):
        v2 = 1-4*xs[i]/sv
        if v2 <= 0: continue
        v = sqrt(v2); t += S[i]*v**5 + D[i]*v**3*(5-2*v2)
    return t/(30*B)
brk = [2, 4, 8, 16, 32, 64, 200, 2000, inf]
pk = lambda kk, sv: 16*kk**4/(sv+4*kk**2) - 4*kk**4/(sv+kk**2)   # per unit dw
base = {kk: quad(lambda sv: dnu(sv)/sv*pk(kk, sv), brk) for kk in (mpf('.5'), mpf('.25'), mpf('.125'))}
print("five-mass P,H,J from dw = dnu/s:", [float(v) for v in base.values()], "(targets .443923, .029693, .001890)")
sl = mpf('1e-8')
print("relative changes:", [float(pk(kk, sl)/v) for kk, v in base.items()], " (A: max 1.59e-5)")
print("added kick at b=20 / massless = g^2 * k1(20 sqrt(s)) ~", g2*20*sqrt(sl)*__import__('mpmath').besselk(1, 20*sqrt(sl)), " (A: 13.29086)")
Efive = quad(lambda sv: dnu(sv)/sv/((1+sv)*(1+4*sv)*(1+16*sv)*(1+64*sv)), brk)
print("five-mass E =", Efive, " (A: 2.44128584e-7); g^2 E =", g2*Efive, " (A: .000003245)")
