# Agent B: Euler-Heisenberg quartic terms from proper-time expansions; spinor vs scalar; SUSY sum
import sympy as sp
x,y,s,m,al,S,P=sp.symbols('x y s m alpha S P',positive=True)
def quartic(expr):
    ser=sp.series(sp.series(expr,x,0,6).removeO(),y,0,6).removeO()
    poly=sp.Poly(sp.expand(ser),x,y); return sum(c*x**i*y**j for (i,j),c in poly.terms() if i+j==4)
# spinor: -1/(8 pi^2 s^3) [x coth x * y cot y]; scalar: +1/(16 pi^2 s^3)[ x/sinh x * y/sin y]
qs=quartic(x*sp.coth(x)*y*sp.cot(y)); qc=quartic(x/sp.sinh(x)*y/sp.sin(y))
print("spinor quartic",sp.factor(qs)," scalar quartic",sp.factor(qc))
# x=eBs, y=eEs (parallel frame); int_0^inf s^4 e^{-m^2 s}/s^3 ds = 1/m^4; e^4=16 pi^2 alpha^2
E,B=sp.symbols('E B',positive=True)
def to_SP(q,pref):
    L=sp.expand(pref*q.subs({x:B,y:E})*16*sp.pi**2*al**2/m**4)
    # express in S=(E^2-B^2)/2, P=E B : solve coefficients c1,c2 of S^2,P^2
    c1,c2=sp.symbols('c1 c2'); target=c1*((E**2-B**2)/2)**2+c2*(E*B)**2
    sol=sp.solve(sp.Poly(sp.expand(L-target),E,B).coeffs(),[c1,c2]); return sp.simplify(sol[c1]),sp.simplify(sol[c2])
sp1=to_SP(qs,-1/(8*sp.pi**2)); sc1=to_SP(qc,1/(16*sp.pi**2))
print("Dirac  c1,c2 =",sp1,"ratio",sp.simplify(sp1[1]/sp1[0]))
print("cplx scalar c1,c2 =",sc1,"ratio",sp.simplify(sc1[1]/sc1[0]))
tot=(sp1[0]+2*sc1[0],sp1[1]+2*sc1[1]); print("1 Dirac + 2 complex scalars (SQED / hypermultiplet):",tot,"split c2-c1 =",sp.simplify(tot[1]-tot[0]))
# numbers: split n_z-n_y = (c2-c1) B^2 for electron, B=2.5 T
import math
alpha=1/137.035999; me=510998.95; T_eV2=195.35277
B2=(2.5*T_eV2)**2; C=2*alpha**2/(45*me**4)
print("QED split at 2.5 T:",3*C*B2)
M=100e9; print("BI shift B^2/(2T) at 2.5T, M=100 GeV:",B2/(2*M**4), " M^2 in tesla:",M**2/T_eV2)
