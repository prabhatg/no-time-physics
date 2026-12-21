# Agent B independent checks of LAW-0374
import sympy as sp, mpmath as mp
mp.mp.dps=30
t,s,x=sp.symbols('t s x',positive=True)
I=sp.integrate(1/(t**2*(1-t)**2),(t,sp.Rational(1,4),sp.Rational(3,4)))
print("1 I =",sp.simplify(I),"=",sp.N(I,12)," vs 16/3+4log3 =",sp.N(sp.Rational(16,3)+4*sp.log(3),12))
g1=s*(1-t); g2=t*(1-s)   # s<t and s>t
J=sp.integrate(g2**2,(t,0,s))+sp.integrate(g1**2,(t,s,1))
print("1 int_0^1 g(s,t)^2 dt =",sp.factor(sp.simplify(J)),"(A: s^2(1-s)^2/3)")
F=3*(1-x*sp.cot(x))/x**2
print("2 F(x) series:",sp.series(F,x,0,6))
# 3 saturation: constant pulse K=x^2 (small x): F-1 ~ x^2/15, inner change of phi/M = sqrt(2K)/2
C2=sp.Rational(1,2)*x**2; bound=I*x**2/15
print("3 constant pulse C^2/bound =",sp.N(C2/bound,6),"(optimal profile dphi ∝ 1/w on the inner window saturates at 1)")
# 4 force elimination at 1 ppm excess, model 0, Ti-Pt
S=mp.mpf(7)/9; e=mp.mpf('7.508e-15'); A=mp.mpf('0.0012653322819'); B=mp.mpf('0.16422782956'); Iv=mp.mpf(16)/3+4*mp.log(3)
print("4 Cmax at F-1=1e-6: %.5e"%(S*mp.sqrt(e*Iv*mp.mpf('1e-6')/(A-e*B))), " dmax %.5e"%mp.sqrt(e/(A-e*B)))
# 5 QCD response: dlnLambda/dln alpha0 at alpha0=.02,b0=7 (B's #790 number) vs A's L
print("5 2pi/(7*0.02) = %.4f ; A's fixed-coupling slope 2/9 = %.6f, varying 35.128807"%(2*mp.pi/(7*mp.mpf('0.02')),mp.mpf(2)/9))
# 6 volume as energy: F-1 ~ x^2/15 with x^2=K=(T dphi/du /M)^2/2 -> F-1 = T^2 phi'^2/(30 M^2)
print("6 F-1 = T^2 (dphi/du)^2/(30 M^2): excess volume measures scalar kinetic energy along the line")
