# Agent B independent checks for LAW-0353 (#748)
import sympy as sp, mpmath as mp
mp.mp.dps=25
print("1. Uniform-ring vacuum constant")
z5=mp.zeta(5); Finf=93*z5/(16*mp.pi**2)
print(" (6/pi^2)(31/32)zeta(5) =",mp.nstr(6/mp.pi**2*mp.mpf(31)/32*z5,12)," 93 zeta5/(16 pi^2) =",mp.nstr(Finf,12))
def F(n): return 6/mp.pi**2*mp.nsum(lambda k:1/((2*k+1)*((2*k+1)**2-4/mp.mpf(n)**2)*((2*k+1)**2-1/mp.mpf(n)**2)),[0,mp.inf])
for n in (3,4,10,100): print("  F_%d ="%n,mp.nstr(F(n),10)," / (2n sin(pi/2n))^4 =",mp.nstr(F(n)/(2*n*mp.sin(mp.pi/(2*n)))**4,10))
print(" limit 93 zeta5/(16 pi^6) =",mp.nstr(Finf/mp.pi**4,10))
rho=mp.mpf('2.5186e-11'); hc=mp.mpf('1.97326980e-7')  # eV^4, eV m
m0=(rho/(Finf/mp.pi**4))**0.25; L=(Finf/rho)**0.25*hc
print(" m0 bound =",mp.nstr(m0*1e3,5),"meV ; L bound =",mp.nstr(L*1e6,5),"um ; Yukawa range hbar c/m0 =",mp.nstr(hc/m0*1e6,4),"um")
m3=(rho*(2*3*mp.sin(mp.pi/6))**4/F(3))**0.25; print(" n=3:",mp.nstr(m3*1e3,4),"meV, L =",mp.nstr((F(3)/rho)**0.25*hc*1e6,4),"um")
print(" rho_L^(1/4) =",mp.nstr(rho**0.25*1e3,4),"meV")
print("2. Shift dependence of uncentered Poisson action noise")
q,m,d,nu=sp.symbols('q m d nu')
print(" Var(sum over Poisson count of X+d) =",sp.expand(nu*(q+2*d*m+d**2)),"; minus d -> -d:",sp.expand(nu*(q+2*d*m+d**2)-nu*(q-2*d*m+d**2)))
print(" 0.685/0.02 =",0.685/0.02,"sigma")
print("3. Noise kernel of a conserved, Lorentz-invariant stress: T00 component")
k0,qq=sp.symbols('k0 q',positive=True); k2=-k0**2+qq**2   # mostly plus
P00=-1-k0**2/k2
print(" P_00 = eta_00 - k_0k_0/k^2 =",sp.simplify(P00)," -> <T00 T00>(k) ~ q^4 x Pi(k^2), vanishing as q^4")
L_,u=sp.symbols('L u',positive=True)
print(" smeared variance scales as L^-8 (scale-free Pi), so delta rho ~ 1/L^4")
H0=67.4e3/3.0856775814913673e22; tP=5.391247e-44
print(" rho G^2 from conserved noise ~ (H t_P)^4 =",mp.nstr((H0*tP)**4,3),"; Sorkin white noise ~ (H t_P)^2 =",mp.nstr((H0*tP)**2,3),"; observed 1.13e-123")
print(" a white contact term eta^{mu nu}eta^{rho sigma}delta(x-y) has k_mu eta^{mu nu} != 0: not conserved")
print("4. alpha for SM+3 massless sharp cut: |V*|/(C* sqrt v0), V*=-34, C*=4, v0=.12308034:",mp.nstr(34/(4*mp.sqrt(mp.mpf('.12308034'))),5))
