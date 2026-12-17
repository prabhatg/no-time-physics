# Agent B: does the cold radial vacuum support small-amplitude oscillons? (symbolic)
import sympy as sp
d,G,f,phi=sp.symbols('delta G f phi',positive=True)
V=G**4*(1-(1+d)**4)**2
ser=sp.expand(sp.series(V,d,0,5).removeO())
c2,c3,c4=[ser.coeff(d,n) for n in (2,3,4)]
print("V = %s delta^2 + %s delta^3 + %s delta^4 + ..."%(c2/G**4,c3/G**4,c4/G**4))
m2=2*c2/f**2; g=6*c3/f**3; lam=24*c4/f**4
leff=sp.simplify(lam-sp.Rational(5,3)*g**2/m2)
print("m^2 = %s, g = %s, lambda = %s"%(m2,g,lam))
print("lambda_eff = lambda - 5 g^2/(3 m^2) = %s  -> %s"%(leff,"negative: the potential opens up, small-amplitude oscillons are allowed" if leff.subs({G:1,f:1})<0 else "positive: no small-amplitude oscillons"))
# end-of-reheating e-fold shift for a matter-like (w=0) phase lasting until rho drops by factor R: Delta N_* = -(1/12) ln R
for R in (1e4,1e8,1e16):
    import math
    dN=-math.log(R)/12; print("w=0 phase with rho dropping by %.0e: Delta N_* = %.2f, Delta n_s ~ 2 Delta N/N^2 = %.5f at N=33"%(R,dN,2*dN/33**2))
