# Agent B, 2026-12-16: numbers behind the new-physics proposals in the deep review of LAW-0201..0220.
import sympy as sp, mpmath as mp
mp.mp.dps = 30
s, b = sp.symbols('s b', positive=True)

print("P2/P6 heat-kernel coefficients")
print(" scalar magnetic prefactor bs/sinh(bs):", sp.series(b*s/sp.sinh(b*s), s, 0, 6).removeO())
print(" exponent b coth(bs)/4:", sp.series(b*sp.coth(b*s)/4, s, 0, 5).removeO())
print(" spinor prefactor bs coth(bs) (both spins):", sp.series(b*s*sp.cosh(b*s)/sp.sinh(b*s), s, 0, 6).removeO())
# Nielsen-Hughes: vacuum charge-screening coefficient per real d.o.f. pair ~ -(-1)^(2S)[(2S)^2 - 1/3]
for S in [sp.Integer(0), sp.Rational(1,2), sp.Integer(1)]:
    print(f"  Nielsen-Hughes S={S}: -(-1)^(2S)[(2S)^2-1/3] =", -(-1)**(2*S)*((2*S)**2 - sp.Rational(1,3)))
H = sp.symbols('H', positive=True)
for xi in [0, sp.Rational(1,6)]:
    print(f"  de Sitter R=12H^2, a1=(1/6-xi)R, xi={xi}: m_eff^2 - m^2 = -a1 =", -(sp.Rational(1,6)-xi)*12*H**2)

print("\nP4 everpresent Lambda (Planck units, H0 = 67.4 km/s/Mpc, Omega_L = 0.685)")
G=mp.mpf('6.67430e-11'); hbar=mp.mpf('1.054571817e-34'); c=mp.mpf('299792458')
tP=mp.sqrt(hbar*G/c**5); lP=c*tP
H0=mp.mpf('67.4')*1000/mp.mpf('3.0856775814913673e22')
HtP=H0*tP; N=(1/HtP)**4
print(" H0*tP =", mp.nstr(HtP,6), " Hubble 4-volume in Planck units N =", mp.nstr(N,4))
print(" 1/sqrt(N) =", mp.nstr(1/mp.sqrt(N),4), "  observed Lambda lP^2 = 3*OmegaL*H^2 =", mp.nstr(3*mp.mpf('0.685')*HtP**2,4),
      " ratio =", mp.nstr(3*mp.mpf('0.685')*HtP**2*mp.sqrt(N),4))
print(" ln(L_H/lP) =", mp.nstr(mp.log(1/HtP),6), " octaves log2 =", mp.nstr(mp.log(1/HtP,2),6))

print("\nP5 octaves of tested inverse-square gravity")
for name,lo,hi in [("torsion balance to lunar ranging",52e-6,3.84e8),("torsion balance to outer planets",52e-6,1e13),
                   ("torsion balance to galaxy (30 kpc)",52e-6,9.26e20),("Planck length to Hubble length",float(lP),float(c/H0))]:
    print(f"  {name}: {mp.nstr(mp.log(mp.mpf(hi)/mp.mpf(lo),2),5)} octaves")

print("\nP1 loop weight of the lightest charged species and N_eff")
w=sp.symbols('w', positive=True)
Neff = 3*(sp.Rational(11,4)*2/(2+sp.Rational(7,8)*4*w))**sp.Rational(4,3)
print(" (T_nu/T_gamma)^3 = 2/(2+3.5w); N_eff(w=1) =", sp.nsimplify(Neff.subs(w,1)), "; dN_eff/dw at 1 =", sp.N(sp.diff(Neff,w).subs(w,1),6))
print(" with sigma(N_eff) = 0.17: sigma(w_e) =", sp.N(0.17/abs(sp.diff(Neff,w).subs(w,1)),3))
for wv in [0.9,1.1,0.44679]:
    print(f"  w={wv}: N_eff = {sp.N(Neff.subs(w,wv),5)}")
