# Agent B independent checks for LAW-0357 (#756)
import sympy as sp, mpmath as mp
mp.mp.dps=20
q=1/(2*mp.e); p0=mp.mpf(781)/840-mp.pi/30; b=mp.log(mp.mpf(47)/45)
print("1. Ensemble response numbers")
print(" Q' = b q (p0 - 29/84) =",mp.nstr(b*q*(p0-mp.mpf(29)/84),9)," (A: .00383777958)")
P=q*p0; print(" Var of b I (n-1) = b^2 P(1-P) =",mp.nstr(b**2*P*(1-P),6)," (A: .000243418)")
print("2. Memory relation for a +/- pair")
s,p,mu,Ep,Em=sp.symbols('s p mu E_p E_m',positive=True)
A=s*p/(Ep-mu*p)+(-1)*s*(-p)/(Em+mu*p)
H=s**2*p**2/(Ep-mu*p)+s**2*p**2/(Em+mu*p)
print(" H - s p A =",sp.simplify(H-s*p*A))
vals={mu:sp.Rational(3,5),s:sp.Rational(4,5),p:sp.Rational(1,2),Ep:1,Em:1}
print(" mu=.6, E=1, p=1/2: A =",sp.N(A.subs(vals),9)," H =",sp.N(H.subs(vals),9)," (A: .879120879, .351648352)")
print("3. Ten-tag decay test (reject when >= 8 mixed)")
from math import comb
tail=lambda pr: sum(comb(10,k)*pr**k*(1-pr)**(10-k) for k in range(8,11))
print(" size at B = .44736:",round(tail(.44736),5),"; power at B = .8673:",round(tail(.8673),5)," (A: .02633, .86298)")
print("4. Odds relation is algebraic: B/(1-B) = R  <=>  B = R/(1+R)")
for Bm in (.44736,.86730,.76404): R=Bm/(1-Bm); print("  B =",Bm," odds R =",round(R,5))
