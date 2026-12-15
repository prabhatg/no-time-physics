"""Agent B: can the gauge action be induced by charged matter, like gravity in LAW-0173?
Part A: LAW-0176 contact formula W_vector = 2 + 12 C, C = -(m/A) E1(1/(2 pi))/2 (gravity.md).
        Pair density m/A needed for -4, and what the full link density would give.
Part B: fully induced hypercharge (no bare F^2 on the order): alpha_Y^-1(MZ) = b_Y/(2 pi) ln(Lambda/MZ),
        with Lambda = 1/ell fixed by the gravity count M^2 ell^2 = W/(24 pi). One-loop, no thresholds."""
from mpmath import mp, e1, log, pi, sqrt, exp
mp.dps=20
x=1/(2*pi); E=e1(x)
print("Part A")
print(" E1(1/(2pi)) =", mp.nstr(E,8))
need=1/E
print(" pair density m/A for W_vector=-4 (C=-1/2):", mp.nstr(need,6))
print("   D0 at that density = m/A e^{-1/(2pi)} =", mp.nstr(need*exp(-x),6), "(continuum D0 = 1)")
mA_obs=0.001222*2/E
print(" LAW-0176 primary state: C = -.001222 -> m/A =", mp.nstr(mA_obs,5), "; ratio needed/observed =", mp.nstr(need/mA_obs,5))
a=sqrt(3)/10
for dens,lab in [(a,"LAW-0175 crossing-link density sqrt(3)/10"),(2*a,"twice that"),(need,"needed")]:
    C=-dens*E/2; print(f"   {lab:45s} m/A={mp.nstr(dens,5):>8}  W_vector={mp.nstr(2+12*C,5)}")
print("\nPart B  (MZ = 91.1876 GeV, reduced Planck M = 2.435e18 GeV, alpha^-1(MZ)=127.95, sin^2=0.2312)")
MZ=mp.mpf('91.1876'); M=mp.mpf('2.435e18')
aY_inv=mp.mpf('127.95')*(1-mp.mpf('0.2312'))
print(" measured alpha_Y^-1(MZ) =", mp.nstr(aY_inv,5))
for W,lab in [(1,"SM W=1"),(24*pi,"W=24pi")]:
    Lam=M*sqrt(24*pi/W); L=log(Lam/MZ)
    print(f" {lab}: Lambda = {mp.nstr(Lam,4)} GeV, ln(Lambda/MZ) = {mp.nstr(L,5)}")
    for bY,blab in [(mp.mpf(41)/6,"SM b_Y=41/6"),(mp.mpf(137)/6,"LAW-0176 rival b_Y=137/6")]:
        print(f"    {blab:26s} induced alpha_Y^-1 = {mp.nstr(bY*L/(2*pi),5)}")
    print(f"    b_Y needed for measured value: {mp.nstr(aY_inv*2*pi/L,5)}  (K2 = 54(b_Y - 1/6) = {mp.nstr(54*(aY_inv*2*pi/L-mp.mpf(1)/6),5)} in 6Y units; SM K2 = 360)")
print("\n Non-Abelian: a fully induced coupling needs net screening, b0 < 0 in the AF convention.")
print(" SU(3) with 2g flavours: b0 = 11 - 4g/3 < 0 needs g >= 9 (17+ flavours); SU(2): (43-8g)/6 < 0 needs g >= 6.")
print(" So color (and weak) self-interaction cannot be fully induced with the observed spectrum: it must come from the order itself.")
