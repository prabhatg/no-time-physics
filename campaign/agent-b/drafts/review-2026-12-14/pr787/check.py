# Agent B independent checks of LAW-0372
import sympy as sp, mpmath as mp
mp.mp.dps=30
x,a,L,G=sp.symbols('x a L G',positive=True)
fD=4*x*(1+x)**2; fg=16*x**2
print("1 fD-fg == 4x(1-x)^2:", sp.expand(fD-fg-4*x*(1-x)**2)==0)
print("1 integrals:", sp.integrate(fg,(x,0,1)), sp.integrate(fD,(x,0,1)), sp.integrate(fD-fg,(x,0,1)))
print("1 diff>0 on (0,1):", sp.solveset(sp.Le(4*x*(1-x)**2,0),x,sp.Interval.open(0,1)))
# 2 one-coupling chain
r,s,j,U=sp.symbols('r s j U')
X=U-s**2/2-2*j**2+r*s+r**2/2   # U stands for U:U
num=(1-a/2)*X+a*(r+s)**2/4
print("2 dust weight:", sp.simplify(num.subs({r:1,s:0,j:0,U:0})))
alpha1=-4*a; Gc=1-2*a; Pq=1-sp.Rational(5,12)*a; D4=G*a/(24*sp.pi)
chain=[-alpha1/4,(1-Gc)/2,sp.Rational(12,5)*(1-Pq),24*sp.pi*D4/G]
print("2 chain all equal a:", all(sp.simplify(c-a)==0 for c in chain))
# 3 shell speeds: g^2=2 pi G a, variance (Lam^2-mu^2)/(16pi^2), L^2=G(Lam^2-mu^2)
pref=2*sp.pi*a*L**2/(16*sp.pi**2)
dexp=-sp.Rational(1,2)*(-sp.Rational(7,3)+4)*pref; dlin=-sp.Rational(1,2)*(-sp.Rational(7,3))*pref
print("3 exp:",sp.simplify(dexp), " lin:",sp.simplify(dlin), " orig Dirac -19/3+8 =",-sp.Rational(19,3)+8)
for LL in (1e-4,1e-6,1e-8):
    print("3 L=%g  exp %.4e  lin %.4e"%(LL,float(dexp.subs({a:1e-5,L:LL})),float(dlin.subs({a:1e-5,L:LL}))))
# 4 PeV screens
me=0.51099895e-3; Eg=1.42e6
dpair=-2*me**2/Eg**2; print("4 pair-decay floor %.3e"%dpair)
print("4 exp width ceiling %.3e"%float(sp.sqrt(-dpair*48*sp.pi/(5*1e-5))))
print("4 lin width ceiling %.3e"%float(sp.sqrt(2.5e-20*48*sp.pi/(7*1e-5))))
# 5 B: constant-delta thresholds at L=1e-4 (rough, illustrative)
print("5 Cherenkov E_th (lin) %.2f TeV"%(me/mp.sqrt(2*4.642e-15)/1e3))
print("5 photon-decay E_th (exp) %.2f TeV"%(me*mp.sqrt(2/3.316e-15)/1e3))
# 6 log piece size
MP=1.22e19
print("6 Delta4 E^2 at 1 PeV, a=1e-5: %.2e"%(1e-5*(1e6)**2/(24*mp.pi*MP**2)))
# 7 J integral and boost
J=mp.quad(lambda t:(t-2)*mp.e**(-t)/t**2,[2,10,40,mp.inf]); print("7 J =",mp.nstr(J,15))
J2=mp.quad(lambda r: r*(mp.e**(-(1+r))/(1+r))**2,[0,5,40,mp.inf]); print("7 J (r form) =",mp.nstr(J2,15))
ch,sh=sp.Rational(5,3),sp.Rational(4,3); T,S,p0,p=sp.symbols('T S p0 p')
e=sp.expand((T*(ch*p0+sh*p)**2-S*(sh*p0+ch*p)**2)-(T*p0**2-S*p**2))
print("7 boost forces T=S:", sp.solve([e.coeff(p0,2),e.coeff(p,2)],[T,S],dict=True), " cosh^2-sinh^2 =",ch**2-sh**2)
# 8 B: scale statement
print("8 a ceiling at L=1: lin %.3e  exp %.3e"%(2.5e-20*48*mp.pi/7, 2.590e-19*48*mp.pi/5))
print("8 Lambda ceiling at a=1e-5 (lin): %.3e GeV"%(2.321e-7*MP))
