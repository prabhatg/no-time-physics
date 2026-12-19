# Agent B independent checks of LAW-0312 (#663) plus B's thick-vortex proposal.
import mpmath as mp, numpy as np, sympy as sp
mp.mp.dps = 30
print("== 1. Diamond (p=q=2) Z3 loop mean from A's determinant formula ==")
for m in (2,):
    A = m**4 + 4*m**2 + 2; B = 1          # matchings of the 4-cycle: empty, 4 single edges, 2 perfect
    d1 = A - 2*B; dw = A + B              # z=1 and z=omega (-z - 1/z = 1)
    num = sp.Rational(d1**4) - sp.Rational(dw**4)   # 1*f(1) + 2*(-1/2)*f(w)
    den = sp.Rational(d1**4 + 2*dw**4)
    print(f"  m={m}: mean Re z = {sp.nsimplify(num/den)}  ; orders.log (n=2, '21') gives -150683/1349942 =", sp.Rational(-150683,1349942) == num/den)

print("\n== 2. Fundamental scalar control: a3=I3/I2, a8=a6=I4/I2 ==")
k = mp.mpf(4)
t_int = lambda f: mp.quad(lambda t: f(t)*mp.e**(k*t)*(1-t*t)**1.5, [-1, 1])
Z = t_int(lambda t: 1)
a3q = t_int(lambda t: t)/Z; a8q = t_int(lambda t: (6*t*t-1)/5)/Z
print("  quadrature a3, a8:", mp.nstr(a3q, 15), mp.nstr(a8q, 15))
print("  Bessel     a3, a8:", mp.nstr(mp.besseli(3,k)/mp.besseli(2,k), 15), mp.nstr(mp.besseli(4,k)/mp.besseli(2,k), 15))
print("  2M3 =", mp.nstr(-2*mp.log(a3q), 10), "(A 1.30920849);  2M8 = 2M6 =", mp.nstr(-2*mp.log(a8q), 10), "(A 3.02345680)")
for kk in (mp.mpf('1e-3'), mp.mpf(4), mp.mpf(1e3), mp.mpf(1e5)):
    r = mp.log(mp.besseli(4,kk)/mp.besseli(2,kk))/mp.log(mp.besseli(3,kk)/mp.besseli(2,kk))
    print(f"  kappa={mp.nstr(kk,3)}: M8/M3 = {mp.nstr(r,8)}   (limits 2 and 12/5)")
print("  8 W8 = 6 W6 because a8 = a6 and W_r = a_r^P/d_r: Casimir ratio 9/4 vs 5/2 cannot appear.")

print("\n== 3. Subdivision polynomial ==")
s = sp.symbols('s')
H = s**3*(259-258*s)
print("  H-1 factorises as", sp.factor(H-1), " ; matches (1-s)(6s-1)(43s^2+7s+1):", sp.expand(H-1 - (1-s)*(6*s-1)*(43*s**2+7*s+1)) == 0)
print("  old coefficient 172 at s=1/6: H_old-1 =", (s**3*(1+172*(1-s))-1).subs(s, sp.Rational(1,6)), " (negative => old bound false, as A says)")

print("\n== 4. 311 rotation test from the 311 transfer ==")
lam = mp.mpf('0.01'); nu = 10000-1-lam; p = (1-lam)/nu; q = 1-p
a8 = lam + nu*(1-(9*q*q-1)/8); w8 = (lam/2)**2/a8**2
h8 = lambda x: (1-w8)*mp.e**(-a8*x) + w8
print("  W8(1,8) =", mp.nstr(h8(1)**8, 7), " W8(8,1) =", mp.nstr(h8(8), 7), " ratio =", mp.nstr(h8(8)/h8(1)**8, 7), "(A 297.346)")

print("\n== 5. B proposal: events as thick centre vortices (1+1 strip of width R, long side T) ==")
# Each event is, with probability f, a vortex whose core has half-width rho (in count-length units).
# A loop encloses a fraction alpha of the core; the group element is G(alpha)=diag(e^{i th},e^{i th},e^{-2i th}),
# th = 2 pi alpha / 3, vortex or antivortex with equal chance (so characters are real parts).
def chars(alpha):
    th = 2*mp.pi*alpha/3
    e1, e2 = mp.e**(1j*th), mp.e**(-2j*th)
    tr = 2*e1 + e2; tr2 = 2*e1**2 + e2**2
    return {3: mp.re(tr)/3, 8: (abs(tr)**2-1)/8, 6: mp.re((tr*tr+tr2)/2)/6}
def alpha(x, R, rho):  # fraction of [x-rho, x+rho] inside [0, R]
    lo, hi = max(x-rho, 0), min(x+rho, R)
    return max(0, hi-lo)/(2*rho)
def V(R, rep, f=mp.mpf('0.1'), rho=mp.mpf(2)):
    # potential per unit T with unit event density: -int dx log(1 - f + f chi_r)
    g = lambda x: -mp.log(1 - f + f*chars(alpha(x, R, rho))[rep])
    pts = sorted(set([-rho, 0, R - rho, rho, R, R + rho]))
    pts = [x for x in pts if -rho <= x <= R + rho]
    return mp.quad(g, pts)
print("  f=0.1, rho=2. Force ratios dV_r/dV_3 (finite differences):")
for R in (0.25, 1, 2, 4, 8, 16, 32):
    R = mp.mpf(R); dR = mp.mpf('1e-3')
    F = {r: (V(R+dR, r) - V(R-dR, r))/(2*dR) for r in (3, 8, 6)}
    print(f"   R={mp.nstr(R,3):>5}: F3={mp.nstr(F[3],6):>10}  F8/F3={mp.nstr(F[8]/F[3],6):>10}  F6/F3={mp.nstr(F[6]/F[3],6):>10}")
print("  thin-vortex limit: sigma3 = -log(1 - 3f/2) per unit area =", mp.nstr(-mp.log(1-mp.mpf(3)/2*mp.mpf('0.1')), 8))
print("  scale: if events sit at the Planck density, QCD's sigma3*l^2 ~ 1.3e-39 needs f ~ 1e-39 (hierarchy, not explained).")
