import sympy as sp
from mpmath import mp, mpf, sqrt
mp.dps=25
A,B,a,b,f,c,P,Dl,X_=sp.symbols('A B a b f c P Delta X')
d=b-1; J=1+2*A*d+B*d**2; X=A+B*d
print("C identity  1-2A+B == J-2bX+Bb^2:",sp.simplify(1-2*A+B-(J-2*b*X+B*b**2))==0)
print("with J=2(b-a)X: C - (Bb^2-2aX) =",sp.simplify((J-2*b*X+B*b**2).subs(J,0)+2*(b-a)*X-(B*b**2-2*a*X)))
# surface quadratic form: trace and Delta
D00=(-3*f*X_+c*P)/2; Drr=-Dl/2; DOO=((1-3*f)*Dl-c*P)/4
print("trace D00+Drr+2DOO =",sp.factor(sp.expand(D00+Drr+2*DOO)),"-> -3f(X+Delta)/2, so A's Y = X + Delta, i.e. Delta = B(a-b)")
print("dlnM/dlnR = 3 rho/rhobar, so f=rho_local/rhobar and threshold f=1/3 <-> dlnM/dlnR=1")
# caps
p=mpf('0.0086543123993'); r=1-2*p; cc=p/r
for Av,Bv in [(1,-1),(mpf(1)/4,-4)]:
    C=1-2*Av+Bv; L=Av-Bv
    ym=-Bv/(L+sqrt(L**2-C*Bv)); yp=(L+sqrt(L**2-C*Bv))/(-C)
    F=lambda y: C*(y**3-1)+3*L*(y**2-1)+3*Bv*(y-1)
    G=lambda y: 3*C*(1-1/y)+3*L*(1-1/y**2)+Bv*(1-1/y**3)
    print("A=%s B=%s: y in (%.6f, %.6f)  H/m < %.6f  density < %.6f"%(Av,Bv,ym,yp,sqrt(2*cc*F(yp)/(3*ym**2)),2*cc*F(yp)/ym**2+G(yp)))
print("(A: .292893,1.707107 .311108 .947218 ; .638410,1.790161 .171787 .922608)")
# K=2I+3zz^T, G=-K/15 -> speeds
print("speeds^2 of G=-K/15: -1/15 =",-1/mpf(15))
# PPN gamma for a site with extra strength alpha: gamma=(1+alpha/2)/(1+alpha)
g=lambda al:(1+al/2)/(1+al)
print("leaf: alpha=(4/3)(1-p)/p -> gamma=%.7f (known .5032524)"%g(mpf(4)/3*(1-p)/p))
# hub: alpha = 8p/(3r); Cassini 1-gamma <= 2.5e-5 at 2 sigma
import mpmath
pmax=mpmath.findroot(lambda q: 1-g(8*q/(3*(1-2*q)))-mpf('2.5e-5'),1e-5)
print("hub site: Cassini 2-sigma (1-gamma<=2.5e-5) gives p <= %.6g (A: 1.87502e-5)"%pmax)
# cold centre at b=.99, A=1, B=-1, theta=1: 1+2t-t^2 = -(d-t)^2
t=sp.symbols('t'); sol=sp.solve(sp.Eq(1+2*t-t**2,-(sp.Rational(-1,100)-t)**2),t)
av=1+sol[0]; print("a =",sp.N(av,10),"(A: .5049009901); a/b =",sp.N(av/sp.Rational(99,100),10),"(A: .5100010001); (a/b)^2 =",sp.N((av/sp.Rational(99,100))**2,8),"(A: .260101)")
