# B check of the LAW-0291 joint bound and its link to the boost (center-of-energy) identity.
from z3 import *
from fractions import Fraction as Fr
import sympy as sp
print("1. Z3: eps >= (1-H)/(1+H) for 0<H<=1, a_i>=1-eps, R<=1+eps, 2R = a+/al+ + a-/al-, H = 2/(1/al+ + 1/al-)")
ap,am,lp,lm,R,e=Reals('ap am lp lm R e')  # lp,lm = 1/alpha
H=2/(lp+lm)
s=Solver()
s.add(lp>0,lm>0,lp+lm>=2,e>=0,ap>=1-e,am>=1-e,ap<=1+e,am<=1+e,R>=1-e,R<=1+e,2*R==ap*lp+am*lm)
s.add(e*(1+H) < 1-H)
print("   counterexample search:",s.check())
s2=Solver(); s2.add(lp==Fr(11,9),lm==Fr(11,9),e==Fr(1,10),ap==Fr(9,10),am==Fr(9,10),R==Fr(11,10),2*R==ap*lp+am*lm)
print("   saturating witness at H=9/11, eps=1/10:",s2.check())
print("2. Extra clock term d needed for eps=1% at H=9/11: d <= (20 eps - 2)/9 =", (20*Fr(1,100)-2)/9)
print("3. Center-of-energy identity dD/dt = P (c=1) means v=dE/dp=p/E:")
p,M=sp.symbols('p M',positive=True); E=sp.Function('E')
sol=sp.dsolve(sp.Eq(E(p).diff(p),p/E(p)),E(p))
print("  ",sol)
Es=sp.sqrt(p**2+M**2); alpha=sp.simplify(M*sp.diff(Es,p,2).subs(p,0))
print("   kinetic slope alpha = rest energy * E''(0) =",alpha," so H = 1 and the joint bound gives eps >= 0")
print("4. Any O(p^2) breaking E = M + alpha p^2/(2M): identity defect dD/dt - P = (alpha-1) p/M + O(p^3)")
a=sp.symbols('alpha',positive=True); Eb=M+a*p**2/(2*M)
print("   v - p/E =",sp.series(sp.diff(Eb,p)-p/Eb,p,0,4))
print("5. Size versus present tests (fractional discrepancy eps=0.10 against bound):")
for name,b in [("Gravity Probe A redshift",1.4e-4),("Galileo 5/6 eccentric orbits",2.5e-5),("MICROSCOPE WEP (species difference)",2.7e-15)]:
    print(f"   {name:38s} {b:.1e}  excess factor {0.10/b:.1e}")
print("   For a dressed clock with 1-H = c*(m/Lam)^2, eps ~ (1-H)/2: GP-A needs (m/Lam)^2 < 2.8e-4/c")
