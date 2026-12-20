# Agent B independent checks for LAW-0356 (#754)
import sympy as sp
q,p,r,z,g=sp.symbols('q p r z g',positive=True)
P=q*p
print("1. Estimator moments (Poisson mean one: P(n=1)=2q, P(n=2)=q, P(n=3)=q/3)")
print(" q = 1/(2e):",sp.N(1/(2*sp.E),8),"; Poisson P(n=2) =",sp.N(sp.exp(-1)/2,8))
E2={'S':P,'A':2*q*p+P,'Abar':2*q*r+P,'D':4*P+q/3*(3*p+6*r)}
EI={'S':P,'A':-P,'Abar':-P,'D':2*P}     # E[X*I]
mean={'S':P,'A':2*q*p-P,'Abar':2*q*p-P,'D':2*P-q/3*3*p}
print(" means:",{k:sp.simplify(v) for k,v in mean.items()})
gap=lambda a,b: sp.simplify((E2[a]+2*z*EI[a])-(E2[b]+2*z*EI[b]))
for b in ('Abar','A','S'): print("  Var(D+zI)-Var(%s+zI) = P*("%b,sp.simplify(gap('D',b)/P),")")
pp=sp.Rational(781,840)-sp.pi/30; dp=sp.Rational(-29,21); zz=dp/(4*pp)
print(" z = p'/(4p) =",sp.N(zz,10),"; 4+6z =",sp.N(4+6*zz,6),"; 2+2p+6z (r=p^2 floor) =",sp.N(2+2*pp+6*zz,6),"; 4+2p+2z =",sp.N(4+2*pp+2*zz,6))
print(" lower bound P(2+2p+6z) with q=1/2e:",sp.N((1/(2*sp.E))*pp*(2+2*pp+6*zz),8)," (A: .17291158)")
print("2. Gauge share before relaxation at a=pi/2, lambda=1: 1/(-eta) =",sp.N(1/(-dp/pp),16)," (A: .5974443152581774)")
print("   withheld phases with lambda=-eta: (47-2cos a)/47 at cos a = +-1/2 ->",sp.N(sp.Rational(46,47),7),sp.N(sp.Rational(48,47),7))
print("3. Determinant check: g = log(1+2/Z) at zero curvature, Z = xyuv-(x+y)(u+v) with all diagonals 3")
Z=3*3*3*3-(6)*(6); print("  Z =",Z," g =",sp.N(sp.log(1+sp.Rational(2,Z)),10)," j =",sp.N(sp.Rational(2,Z+2),10))
print("   and log((47-2cos a)/45) at pi/2 =",sp.N(sp.log(sp.Rational(47,45)),10))
