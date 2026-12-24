import numpy as np, sympy as sp
print("1. Skyrme replay: see skyrme.out (ANW calibration from N and Delta; M_int 72.923 = massless Skyrme soliton)")
print("   D with static mass M0: -2.9828*0.86484011/0.93827209 = %.4f (A -2.7494); with physical M_N: -2.9828"%(-2.9828*0.86484011/0.93827209))
u,mu,v,P,Om,d,K,C=sp.symbols('u mu v P Omega d K C',positive=True)
p2=u/4-mu**2; beta=sp.sqrt(1-4*mu**2/u)
W=sp.Rational(3,2)*beta/(8*sp.pi)*8*p2**2/15
print("2. spin-2 pair weight - u^2/(160 pi) beta^5 =",sp.simplify(W-u**2/(160*sp.pi)*beta**5)," ; no delta at u=0 (W(0)=0 for mu=0: %s)"%sp.limit(W.subs(mu,0),u,0))
dV=24*sp.pi*K*C**2/d**3; Pw=4*sp.pi*K*C**2*2*Om**4/(3*v**3)
print("3. emission ratio 9 v^3 P/(Omega^4 d^3 dV) =",sp.simplify(9*v**3*Pw/(Om**4*d**3*dV)))
# static contrast: U=I -> 3-3=0 ; half-turn about n -> 3*1-(-1)=4 ; about perpendicular -> 3*(-1)-(-1)=-2
print("   bracket values (same, half-turn about n, about perpendicular): 0, 4, -2 -> contrast 6 x 4 pi K C^2/d^3")
