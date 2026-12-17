# Agent B checks on the published LAW-0266 (#572)
import mpmath as mp, sympy as sp
mp.mp.dps=30
M=mp.mpf('2.435e18'); mpr=mp.mpf('.938272'); f=mp.sqrt(M*mpr); beta=1/mp.sqrt(6)
G=mp.mpf('1555848.307'); H2=G**4/(3*M**2)
B=16*mp.pi**2
msig=mp.mpf('9059.32'); m0=mp.mpf('.0755')**2/f
P=msig*m0*M*f/(8*beta); print("P = %.6e GeV^4 (A: 3.85012e19)"%P)
def C(D,U,Q,U2=None,L=1100):  # seven flavors: D(3), two Q (6 each), two U (3 each), L (2)
    U2=U if U2 is None else U2
    return (3*D**4+6*Q**4*2+3*U**4+3*U2**4+2*L**4)/B
for lab,(D,U,Q) in (("45/300/45",(45e3,300e3,45e3)),("100/100/30",(100e3,100e3,30e3))):
    c=C(D,U,Q); r=c/P
    rng=mp.mpf('52.32466')/mp.sqrt(1-r**2) if r<1 else None
    print("%s: C=%.6e, C/P=%.6f, range=%s"%(lab,c,r,("%.4f um"%rng) if rng else "saddle (C/P>1)"))
print("Z3 witness C for 100/100/30: 5760869217500000000 ; mine %.10e"%C(100e3,100e3,30e3))
R=mp.mpf('.052662')*H2*f**2/2; print("origin budget R = %.2f GeV^4 (A: 19817.32)"%R)
print("light mass at 100/100/30: %.5f meV (A: 3.72875)"%(mp.mpf('197.3269804e-9')/(mp.mpf('52.9204e-6'))*1e3))
# partner response r(t) = t - t^2 ln(1+1/t) = int_0^1 t u/(t+u) du  (symbolic)
t,u=sp.symbols('t u',positive=True)
print("r(t) identity:",sp.simplify(sp.integrate(t*u/(t+u),(u,0,1))-(t-t**2*sp.log(1+1/t))))
# single color triplet, m=30 TeV, sqrt(Delta)=1.4 MeV: R >= C/2 * .98 t/(1+50t), C = 3 m^4/16pi^2
m=mp.mpf(3e4); Dl=mp.mpf('1.4e-3')**2; tt=Dl/m**2; Cc=3*m**4/B
rr=tt-tt**2*mp.log(1+1/tt)
print("one triplet: exact R = %.3f GeV^4, bound %.3f, A: >=16.42 ; .005V* = %.4f"%(Cc/2*rr*2, Cc/2*mp.mpf('.98')*tt/(1+50*tt)*2, mp.mpf('.005')*mp.mpf('2992.89')))
# common-shift ceiling (A: Delta0 = .005 V* 16pi^2/(15Q^2+6U^2+2L^2))
for Q,U,lab in ((45e3,300e3,"45,300"),(575e3,30e3,"575,30")):
    D0=mp.mpf('.005')*mp.mpf('2992.89')*B/(15*Q**2+6*U**2+2*1100**2)
    print("D=Q,U=%s: sqrt(Delta0) = %.2f keV"%(lab,mp.sqrt(D0)*1e6))
