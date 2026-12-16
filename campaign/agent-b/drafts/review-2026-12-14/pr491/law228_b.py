# Agent B independent checks of LAW-0228 (#491), written from transfer.md without A's scripts.
from mpmath import mp, mpf, sqrt, besselk, quad, inf, log, exp
import sympy as sp
mp.dps = 30
P = mpf('0.443923313481635'); H = mpf('0.0296930900839314'); J = mpf('0.00189014247736816')
print("== 1. Caps ==")
print("(16H-P)/45 =", (16*H-P)/45, " worst 1%:", (16*H*mpf('1.01')-P*mpf('0.99'))/45, " (A: .00069258062, .00089680568)")
print("(16J-H)/45 =", (16*J-H)/45, " worst 1%:", (16*J*mpf('1.01')-H*mpf('0.99'))/45, " (A: .00001220422, .00002552319)")
s = sp.symbols('s', positive=True)
f = lambda x: 3/((1+x)*(1+4*x))
print("16 f(4s) - f(s) =", sp.factor(sp.simplify(16*f(4*s) - f(s))), "  [45/L(s)]")
print("== 2. k1(d sqrt s) <= 1/L(s) for d >= 10 (grid) ==")
k1 = lambda z: z*besselk(1, z)
worst = mpf(-1)
for d in (10, 12, 20, 50):
    for j in range(-60, 41):
        sv = mpf(10)**(mpf(j)/10)
        L = (1+sv)*(1+4*sv)*(1+16*sv)
        worst = max(worst, k1(d*sqrt(sv))*L)
print("max of k1(d sqrt s) L(s) over grid:", worst, " (must be <= 1)")
print("== 3. Sharpness sequence (light and heavy atoms) ==")
r = lambda x: (1+x)/(1+16*x)
fm = lambda x: 3/((1+x)*(1+4*x))
for jj in (3, 6, 9):
    x, y = mpf(10)**(-jj), mpf(10)**jj
    lam = (H/P - r(y))/(r(x) - r(y))
    nux, nuy = lam*P/fm(x), (1-lam)*P/fm(y)
    Jseq = nux*fm(16*x) + nuy*fm(16*y)
    print(f"j={jj}: light weight {nux}, heavy weight {nuy}, implied J {Jseq}")
print("limit J = (16H-P)/15 + (P-H)/240 =", (16*H-P)/15 + (P-H)/240, " (A: .00380370)")
print("== 4. Mixed delayed response for the single shared pole ==")
sat = mpf('13.29103908'); rec = mpf('155.6807759')
print("record/sqrt(s) =", rec/sqrt(sat), " (A: 42.7027181)")
print("== 5. Extra kick fraction at b = 10 ==")
B = 8*log(2)/3
S = [64,0,84,0,2]; D = [0,64,0,11,0]; xs = [mpf('0.5'),1,2,4,8]
def dnu(sv):
    t = mpf(0)
    for i in range(5):
        v2 = 1-4*xs[i]/sv
        if v2 <= 0: continue
        v = sqrt(v2); t += S[i]*v**5 + D[i]*v**3*(5-2*v2)
    return t/(30*B)
b = mpf(10)
five = quad(lambda sv: dnu(sv)*k1(sqrt(sv)*b), [2, 4, 8, 16, 32, 64, 200, inf])
W = mpf('114.54140036')
print("five-mass", five, " (A: 1.91e-8);  single pole", W*k1(sqrt(sat)*b), " (A: 1.29e-13)")
print("tidal trace sign: -int s K0 dnu at b=10 =", -quad(lambda sv: dnu(sv)*sv*besselk(0, sqrt(sv)*b), [2, 4, 8, 16, 32, 64, 200, inf]))
print("== 6. Enclosed 'mass' A(b) = 1 + int k1 dnu versus b (decreasing means a negative-density exterior) ==")
for bb in (1, 2, 5, 10):
    bb = mpf(bb)
    print(" b =", bb, " A(b) - 1 =", quad(lambda sv: dnu(sv)*k1(sqrt(sv)*bb), [2, 4, 8, 16, 32, 64, 200, inf]))
