# Agent B independent checks of LAW-0373
import sympy as sp, mpmath as mp
mp.mp.dps=30
K=mp.mpf('0.76627197503'); me=mp.mpf('0.510999e-3'); Eg=mp.mpf('1.42e6')
Bm=2*me**2/Eg**2
Ro=32*K/mp.mpf('43e-6'); Rp=(K/(6*mp.pi*Bm))**(mp.mpf(1)/3)
print("1 orbit R %.2f  photon R %.2f  ratio %.4f"%(Ro,Rp,Rp/Ro))
Ro6=32*K/mp.mpf('6e-6'); print("1 orbit R with a 6 ppm screen %.4g, ratio to photon R %.3f"%(Ro6,Rp/Ro6))
print("1 photon R if pair floor were 10x tighter %.4g"%((K/(6*mp.pi*Bm/10))**(mp.mpf(1)/3)))
# 2 radiation moments
w=sp.symbols('w',positive=True)
ex=sp.Rational(1,2)*sp.integrate(w*(1-w),(w,sp.Rational(1,4),sp.Rational(3,4)))
ph=2*sp.integrate((1-w)**2/w,(w,sp.Rational(1,4),sp.Rational(3,4)))
print("2 excess/G =",ex," photon/G =",sp.nsimplify(ph),"=",sp.N(ph,10)," Dirac/G =",sp.N(ph+ex,10))
a=sp.symbols('a'); print("2 11/192 * 1/(32pi) with alpha1=-4a:", sp.simplify(ex/(32*sp.pi)*4*a), " coefficient 11/6144:", sp.Rational(11,192)/32==sp.Rational(11,6144))
GN_M2=(mp.mpf('1e6')/mp.mpf('1.22089e19'))**2; al=mp.mpf('4e-5')
G=GN_M2*al/(32*mp.pi); S=G*mp.mpf(11)/192
print("2 G at 1 PeV %.5e  excess %.4e"%(G,S))
m1,m2=mp.mpf('.01399191'),mp.mpf('.02126314')
N=25*(m1+m2)*(GN_M2/(2*mp.pi))/S**2   # B's inferred variance normalisation: moments x G_N M^2/(2 pi)
print("2 decays per channel for 5 sigma %.3e (normalisation inferred by B)"%N)
for M in ('1e9','1e11'):
    g=(mp.mpf(M)/mp.mpf('1.22089e19'))**2; s=g*al/(32*mp.pi)*11/192
    print("2   at M=%s GeV: %.2e"%(M,25*(m1+m2)*(g/(2*mp.pi))/s**2))
# 3 conformal ambiguity
Om,rho=sp.symbols('Omega rho',positive=True); g4=sp.diag(1,-1,-1,-1)
detg=sp.sqrt(-(Om**2*g4).det()); print("3 Poisson mean density*sqrt(-g):", sp.simplify((rho/Om**4)*detg), "(unchanged)")
v=sp.Matrix(sp.symbols('v0:4')); print("3 null cone scales by Omega^2:", sp.simplify((v.T*(Om**2*g4)*v)[0]/(v.T*g4*v)[0]))
# 4 dimensional transmutation
mu,al0,b0,lam=sp.symbols('mu alpha0 b0 lambda',positive=True)
Lq=mu*sp.exp(-2*sp.pi/(b0*al0))
print("4 cutoff mu->lambda*mu at fixed alpha: Lambda_QCD ratio", sp.simplify(Lq.subs(mu,lam*mu)/Lq))
amp=sp.diff(sp.log(Lq),al0)*al0
print("4 dlnLambda/dln alpha0 =",sp.simplify(amp)," at alpha0=0.02,b0=7:", sp.N(amp.subs({al0:sp.Rational(2,100),b0:7}),4))
