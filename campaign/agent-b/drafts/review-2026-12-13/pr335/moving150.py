"""Agent B: re-derive A's LAW-0150 moving-geometry elimination (velocity/scalar.md) from the printed
eighth scalar F8 (velocity/scalar.log, shared input) with Agent B's own algebra:
(1) the delayed-X1 terms chi*(eta^2/54 - T^2/3) + chi^2/12 and the normal term 32 N^2/55 as in scalar.py;
(2) all gradient equations -> 2 T eta^2 = 81;  (3) weighted Euler 4F - E F = 54 T;
(4) contradiction with F = 0 at a joint solution; (5) what a single extra weight-one term would do."""
import sympy as s
P,Q,Z,U,T,eta,chi=s.symbols('P Q Z U h10 Y1 chi')
line=[l for l in open('scalar.log') if l.startswith('F8 ')][0]
F8=s.sympify(line[3:].strip(),locals={'P':P,'Q':Q,'Z':Z,'U':U,'h10':T,'Y1':eta})
F=s.expand(F8+chi*(eta**2/54-T**2/3)+chi**2/12+s.Rational(32,55)*U**2)
w={P:2,Q:2,Z:2,U:2,chi:2,eta:1,T:1}
E=sum(i*k*F.diff(k) for k,i in w.items())
print('4F - E F =',s.factor(4*F-E))
eqs=[F.diff(k) for k in (P,Q,Z,U,chi)]
sol=s.solve(eqs,[P,Q,Z,U,chi],dict=True); assert len(sol)==1; sol=sol[0]
print('transverse/normal/delayed solution:',{str(k):s.factor(v) for k,v in sol.items()})
FT=s.expand(F.subs(sol))
print('reduced F:',FT)
print('dF/dT on that locus:',s.factor(FT.diff(T)),' -> 2 T eta^2 = 81')
print('dF/deta on that locus:',s.factor(FT.diff(eta)))
# a critical point of the known part alone:
crit=s.solve([FT.diff(T),FT.diff(eta)],[T,eta],dict=True)
print('critical points of known part (T,eta):',crit)
for c in crit:
    print('  F at it:',s.nsimplify(FT.subs(c)),' (joint solution needs F=0)')
# role of the unknown weight-4 remainder R(eta,...): Euler argument independent of it.
# sensitivity: one extra weight-one term c*eta would change 4F-EF by 3 c eta
c=s.Symbol('c'); G=F+c*eta
print('with a stray term c*eta: 4F-EF =',s.factor(4*G-sum(i*k*G.diff(k) for k,i in w.items())))
