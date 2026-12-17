# Agent B independent checks of LAW-0239 (#515)
import sympy as sp, mpmath as mp
mp.mp.dps=70
X,q,K,V,U,eps=sp.symbols('X q K V U epsilon',positive=True)
z=sp.sqrt(q)
L=z*X-q*V+K*(q-1)**2/2
# 1. constraint branch and principal part
Xs=sp.solve(sp.diff(L,q),X)[0]
print("1a X on branch == 2z(U-Kq):", sp.simplify(Xs-2*z*(K+V-K*q))==0)
Lqq=sp.diff(L,q,2).subs(X,Xs); D=3*K*q-(K+V)
print("1b L_qq == D/(2q):", sp.simplify(Lqq-D/(2*q))==0)
PXX=-(sp.diff(L,X,q)**2/sp.diff(L,q,2)).subs(X,Xs)
print("1c P_XX == -1/(2D):", sp.simplify(PXX+1/(2*D))==0)
cs2=sp.simplify(z/(z+2*Xs*PXX))
print("1d timelike speed^2 == D/(5Kq-3U):", sp.simplify(cs2-D/(5*K*q-3*(K+V)))==0)
v=cs2.subs({V:0,q:sp.Rational(99,100)})
print("1e speed^2 at V=0,q=.99 =", sp.nsimplify(v), "; delay sqrt(195/197)-1 =", mp.nstr(mp.sqrt(mp.mpf(195)/197)-1,6))
print("1f counterstreaming factor speed^2 (1+e)/(1-e) at e=2:", sp.Rational(3,-1))
# 2. scalaron potential: U=3M^2m^2(1-1/Phi)^2/4 with q=Phi^2 gives K(q-1)^2/2, K=3M^2m^2/8
M,m,Phi=sp.symbols('M m Phi',positive=True)
Upot=3*M**2*m**2*(1-1/Phi)**2/4
qq=sp.symbols('qq',positive=True)
ser=sp.series(Upot.subs(Phi,sp.sqrt(qq)),qq,1,3).removeO()
print("2  second-order coeff == K/2 with K=3M^2m^2/8:", sp.simplify(sp.diff(ser,qq,2)/2-(3*M**2*m**2/8)/2)==0)
# 3. Markov heating: L'(0)^2 = r'^2/(4r), r = nu K exp(-2 sqrt(2/3) s/M); heating (gamma/2) Q^3/(6 pi^2)
nu,s,Q=sp.symbols('nu s Q',positive=True)
r=nu*(3*M**2*m**2/8)*sp.exp(-2*sp.sqrt(sp.Rational(2,3))*s/M)
g2=sp.simplify((sp.diff(r,s)**2/(4*r)).subs(s,0))
print("3a L'(0)^2 =", g2)
print("3b heating = (L'^2/2) Q^3/(6pi^2) =", sp.simplify(g2/2*Q**3/(6*sp.pi**2)), "(A: nu m^2 Q^3/(48 pi^2))")
# 4. Fisher information for eta from two snapshots
p=mp.mpf('0.1'); r_=1-2*p; c=p/r_
Mpl=mp.mpf('2.435e18'); mm=mp.mpf('20e-12')  # GeV
def fg(y,eta):
    f=(1-3*eta)*(y**3-1)+6*eta*(y**2-1)-3*eta*(y-1)
    g=3*(1-3*eta)*(1-1/y)+6*eta*(1-1/y**2)-eta*(1-1/y**3)
    return f,g
def Lobs(eta,rho):
    y=mp.findroot(lambda y: 2*c*fg(y,eta)[0]/y**2+fg(y,eta)[1]-rho, 1+rho)
    f,g=fg(y,eta); return mp.log((rho-g)/(2*p*rho))
Is=0
for T,gs in [(mp.mpf('0.204'),50),(mp.mpf('160'),mp.mpf('106.75'))]:
    rho=mp.pi**2*gs*T**4/(30*p*Mpl**2*mm**2)
    d=mp.diff(lambda e: Lobs(e,rho), 1)
    print("4  T=%s GeV rho=%s  dL/deta=%s"%(mp.nstr(T,4),mp.nstr(rho,5),mp.nstr(d,4)))
    Is+=d**2/mp.mpf('0.01')**2
print("4  I_eta =", mp.nstr(Is,4), "(A: 1.28e-15; A's partials -5.47e-34, -3.57e-10)")
# 5. Agent B: cosmological bound on the monitor strength nu (order of magnitude).
# Heating per volume nu m^2 Q^3/(48 pi^2) with the smallest cutoff Q = m, everywhere, for one Hubble time,
# must not exceed today's critical density 3 M^2 H0^2.
mev=mp.mpf('0.020'); H0=mp.mpf('1.4385e-33'); MP=mp.mpf('2.435e27')   # eV
rate1=mev**5/(48*mp.pi**2)            # eV^5 per unit nu
rhoc=3*MP**2*H0**2
nu_max=rhoc*H0/rate1
Kc=3*MP**2*mev**2/8
print("5a heating at Q=m:", mp.nstr(rate1,4), "eV^5 per nu; in W/m^3:", mp.nstr(rate1*1.602176634e-19/(1.97327e-7)**3/6.582119569e-16,4))
print("5b nu <~", mp.nstr(nu_max,3), "from injection over 1/H0 below rho_crit =", mp.nstr(rhoc,4),"eV^4")
print("5c allowed event density nu K <~", mp.nstr(nu_max*Kc,3), "eV^4 = (", mp.nstr((nu_max*Kc)**0.25/1e3,3), "keV)^4; K =", mp.nstr(Kc,3),"eV^4")
