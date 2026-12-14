"""Agent B: independent check of A's PR #336 exact moving witness (seventh.md) with B's own algebra.
P = x^2 y^6/3 (l^2 + 54 z - 16A - 8RV^3/27 + 21R - 6K0 - 27I - 54 D0^2/5) + sigma G + 6/5 x y^2 u6 n_c,
l = z^2 + 23AR/18 - (R-I)^2/4 + (K0^2 - chi/y^2)/2, sixth equation z l + 27/2 = 0, G = r x^2 v y^2/9.
At sigma = chi = 0 this is the #334 primitive (B verified M = dP at fixed z on #313)."""
import sympy as s
u0,u6,u8,W,r,k,x,v,y,z,chi,sig,n,Lr,Vr=s.symbols('u0 u6 u8 W r k x v y z chi sigma n L V')
R=r/x; I=u8/y; V_=x*v/y**2; A=W*V_/y; K0=k/y; D0=u6/y
l=z**2+s.Rational(23,18)*A*R-(R-I)**2/4+(K0**2-chi/y**2)/2
G=r*x**2*v*y**2/9
P=x**2*y**6/3*(l**2+54*z-16*A-s.Rational(8,27)*R*V_**3+21*R-6*K0-27*I-s.Rational(54,5)*D0**2)+sig*G+s.Rational(6,5)*x*y**2*u6*n
f=[u0,u6,u8,W,r,k,x,v,y]
M=[s.diff(P,c) for c in f]
# separator identity
print('v M_v - W M_W =',s.factor(s.simplify(v*M[7]-W*M[3])))
# witness
d=s.Rational(119,8)
w={x:1,y:1,v:Vr,u0:0,u6:0,n:0}
rr=144/(23*Lr); w.update({r:rr,u8:rr-27/Lr,k:3/Lr,W:9*(6-d)/(23*Lr*Vr),z:-27/(2*Lr),sig:8*Vr**2/3,chi:8*rr*Vr**3/(9*Lr)})
def red(e):
    e=s.together(s.expand(e)); num,den=s.fraction(e)
    num=s.rem(s.rem(s.expand(num),Lr**3+s.Rational(2142,23),Lr),Vr**3-s.Rational(3213,128),Vr)
    return s.simplify(num), den
print('l - L ->',red(l.subs(w)-Lr)[0])
print('sixth z*l + 27/2 ->',red((z*l+s.Rational(27,2)).subs(w))[0])
for c,m in zip(f,M): print('dP/d%s ->'%c, red(m.subs(w))[0])
print('G at witness =',s.simplify(G.subs(w)),' (nonzero)')
print('dP/dsigma = G; dP/dchi =',s.simplify(s.diff(P,chi).subs(w)))
print('real roots: L =',s.N(-s.Rational(2142,23)**s.Rational(1,3) if False else -(s.Rational(2142,23))**s.Rational(1,3)),' V =',s.N(s.Rational(3213,128)**s.Rational(1,3)))
# numeric sanity at real roots
Ln=-s.Rational(2142,23)**s.Rational(1,3); Vn=s.Rational(3213,128)**s.Rational(1,3)
num={Lr:Ln,Vr:Vn}
print('numeric max |dP| at real witness:',max(abs(s.N(m.subs(w).subs(num),30)) for m in M),' |sixth|:',abs(s.N((z*l+s.Rational(27,2)).subs(w).subs(num),30)))
print('witness values r,u8,k,W,z,sigma,chi:',[s.N(e.subs(num),8) for e in (w[r],w[u8],w[k],w[W],w[z],w[sig],w[chi])])
print('charged product x y r v =',s.N((rr*Vr).subs(num),8))
