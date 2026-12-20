import sympy as sp
x=sp.symbols('x')
def P(b): return sp.expand(sum(sp.Integer(bi)*sp.rf(x,r)/sp.factorial(r) for r,bi in enumerate(b)))
print("== 1. Moment polynomial P(x)=sum b_r (x)_r/r!; P(1/2) normalisation, P(1) sets the sign of the log (growth) term")
for name,b in [("Johnston link J (1)",[1]),("A's signed S (3,-4)",[3,-4]),("A's limit T (5,-25,36,-16)",[5,-25,36,-16]),("Benincasa-Dowker 4D (1,-9,16,-8)",[1,-9,16,-8])]:
    p=P(b); vals=[p.subs(x,v) for v in [sp.Rational(1,2),1,sp.Rational(3,2),2]]
    print(" %-30s P = %s ; P(1/2),P(1),P(3/2),P(2) = %s ; roots %s"%(name,sp.factor(p),vals,sp.solve(p,x)))
pT=P([5,-25,36,-16]); pB=P([1,-9,16,-8]); pE=P([1,-4,5,-2])
print(" P_T'(1) =",sp.diff(pT,x).subs(x,1),"(A: -1/3)")
print(" T - BD = (4,-16,20,-8) = 4*(1,-4,5,-2); P(1,-4,5,-2) =",sp.factor(pE),"-> T = BD + 4E:",sp.simplify(pT-(pB+4*pE))==0)
print(" so the sharp-line kernel is the Benincasa-Dowker d'Alembertian layer list plus a normalised piece vanishing at 1, 3/2, 2")
print(" leading growth Re q/m = (pi/2) * 6 j P(1) * eta: J grows (P(1)=1), S decays (P(1)=-1), T and BD vanish at leading order")
print("== 2. Kallen-Lehmann: a positive measure mu has int dmu/(s+t) ~ mu_total/s; a response O(s^-2) forces mu_total = 0 -> mu = 0")
s,t=sp.symbols('s t',positive=True)
import mpmath as mp
print(" example, mu = e^-t dt (total 1): s*int e^-t/(s+t) at s=1e4 =",mp.nstr(mp.mpf(10)**4*mp.e**(mp.mpf(10)**4)*mp.expint(1,mp.mpf(10)**4),8),"-> 1")
