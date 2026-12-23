import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
F,v,mu,b=sp.symbols('F v mu b',positive=True)
V=mu**2*F**2/2*(1+b*(1-F**2/v**2)**2)
print("1. Q-ball: m0^2 =",sp.simplify(sp.diff(V,F,2).subs(F,0)),"; 2V/F^2 at F=v:",sp.simplify((2*V/F**2).subs(F,v)))
K=sp.simplify(sp.diff(V,F,2).subs(F,v)-mu**2); print("   K = V''(v)-mu^2 =",K, "; V'(v)=",sp.simplify(sp.diff(V,F).subs(F,v)))
cs2=sp.simplify(K/(K+4*mu**2)); print("   cs^2 =",cs2)
bb=sp.solve(sp.Eq(cs2,sp.Rational(1,3)),b); print("   cs^2=1/3 <=> b =",bb," (zero trace of delta rho-3 delta p is the same condition)")
m0=sp.sqrt(mu**2*(1+b)); D=sp.sqrt(K+4*mu**2)
print("   b=1/2: Delta/m0 =",sp.simplify((D/m0).subs(b,sp.Rational(1,2))),"; mu/m0 =",sp.nsimplify(sp.simplify((mu/m0).subs(b,sp.Rational(1,2)))),"= %.5f -> binding %.4f%%"%(np.sqrt(2/3),100*(1-np.sqrt(2/3))))
print("2. profiles: see prof.py / prof.out (thin-wall shooting)")
print("3. surface identity: int N j grad ln F = (w/2) int grad F^2 = boundary term -> 0 (divergence theorem)")
print("4. comagnetometer pairs, signal d = 10.41238*(K_i - r K_j) nHz, signed gyromagnetic ratios (MHz/T)")
g={'H':42.577,'Xe129':-11.777,'He3':-32.434}
Kk={'H':0.6377,'Xe129':0.658*-0.6377+0.020*0.6377,'He3':0.87*-0.6377+(-0.03)*0.6377}
for i,j in [('Xe129','H'),('Xe129','He3'),('He3','H')]:
    rr=g[i]/g[j]; print("   %s/%s r=%.4f d=%.3f nHz (K_i=%.3f K_j=%.3f)"%(i,j,rr,10.41238*(Kk[i]-rr*Kk[j]),Kk[i],Kk[j]))
print("5. U(1)_X = U(1)_T3R check: anomalies per generation with X(u_R,d_R,nu_R,e_R)=(1,-1,1,-1), LH neutral")
u,d,n,e=1,-1,1,-1
print("   SU3^2 X:",u+d," Y^2 X (Y_R: 2/3,-1/3,0,-1):",3*((2/3)**2*u+(-1/3)**2*d)+(-1)**2*e," grav:",3*u+3*d+n+e," X^3:",3*u**3+3*d**3+n**3+e**3," Y X^2:",3*((2/3)*u**2+(-1/3)*d**2)+(-1)*e**2)
