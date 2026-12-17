# Agent B checks for LAW-0272 (#584)
import mpmath as mp, sympy as sp
mp.mp.dps=30
print("1. pair-cut identity: fermion + scalar cut = s(a^2+b^2)")
s,mi,mj,a,b=sp.symbols('s m_i m_j a b',real=True)
F=(s-(mi+mj)**2)*a**2+(s-(mi-mj)**2)*b**2; S=(mi+mj)**2*a**2+(mi-mj)**2*b**2
print("   F+S-s(a^2+b^2) =",sp.simplify(F+S-s*(a**2+b**2)))
print("2. radial-angular contrast at sqrt(s)=n")
m=mp.mpf(1100); n=mp.mpf('9059.320649'); y=mp.mpf('.02549897756'); h=mp.mpf(246)/mp.sqrt(2); u=y*h
d=(mp.sqrt((n-m)**2+4*u**2)-(n-m))/2; D=n-m+2*d; l=m-d
beta=lambda mi,mj,ss: mp.sqrt((1-(mi+mj)**2/ss)*(1-(mi-mj)**2/ss))
dW=4*m*n*u**2/D**2*beta(l,l,n**2)
print("   gap %.7f MeV; W_ss - W_aa = %.8f GeV^2 (A: 12.00832945); ppm vs 4695121.978: %.5f"%(d*1e3,dW,dW/mp.mpf('4695121.978')*1e6))
print("3. axion")
f=mp.sqrt(mp.mpf('.938272')*mp.mpf('2.435e18')); chi=mp.mpf('.0755')**4
ma=mp.sqrt(chi)/f; hbarc=mp.mpf('1.97327e-16') # GeV m
print("   f=%.5e GeV, m_a=%.4f meV, Compton wavelength hbar c/m_a = %.3f um (A's force range 52.325 um)"%(f,ma*1e12,hbarc/ma*1e6))
g=abs(mp.mpf(8)/3-mp.mpf('1.92'))/(mp.mpf('137.036')*2*mp.pi*f)
print("   g_agamma = %.3e GeV^-1"%g)
print("4. axion quality from the trace coupling: theta = (1e-10/3.205e-6 GeV^4) x J")
k=mp.mpf('1e-10')/mp.mpf('3.205e-6')
GeV4_kgm3=mp.mpf('2.32e20')  # 1 GeV^4 in kg/m^3 (energy density / c^2)
rho_L=mp.mpf('2.5e-47')
for lab,J in [("dark energy today (if J = W(1) is the cold vacuum energy)",rho_L),("lab matter, 5.5 g/cm^3",mp.mpf(5500)/GeV4_kgm3),("neutron-star core, 5e17 kg/m^3",mp.mpf('5e17')/GeV4_kgm3)]:
    th=k*J; print("   %s: J=%.2e GeV^4 -> theta=%.1e, d_n ~ %.1e e cm"%(lab,J,th,th*mp.mpf('1.52e-16')))
print("5. if the graded symmetry is supersymmetry broken by the order field's top energy G^4")
G=mp.mpf('1555848.307'); M=mp.mpf('2.435e18')
print("   F = G^2 -> gravitino mass F/(sqrt3 M) = %.3f keV"%(G**2/(mp.sqrt(3)*M)*1e6))
