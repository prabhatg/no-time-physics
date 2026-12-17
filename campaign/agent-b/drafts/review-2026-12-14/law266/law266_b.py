# Agent B checks for LAW-0266 (from A's report; code not yet published). Symbolic where marked.
import sympy as sp, mpmath as mp
z,k,L,c0,c1,c2=sp.symbols('z k L c0 c1 c2',real=True)
# one Dirac multiplet with m^2(z)=m^2 z: W = -k z^2 (ln z + L - 3/2), k = d m^4/(16 pi^2), plus any quadratic counterterm
W=-k*z**2*(sp.log(z)+L-sp.Rational(3,2))+c0+c1*z+c2*z**2
W0=sp.limit(W,z,0); W1=W.subs(z,1); dW=sp.diff(W,z); dW0=sp.limit(dW,z,0); dW1=dW.subs(z,1)
comb=sp.simplify(2*(W0-W1)+dW0+dW1)
print("symbolic: 2[W(0)-W(1)]+W'(0)+W'(1) =",comb,"  (A: -sum d m^4/16pi^2; counterterms and mu cancel)")
# range of the light scalar
hbarc=197.3269804e-9  # eV m
for m in (3.7712e-3,3.729e-3):
    print("m = %.4f meV -> range %.2f um"%(m*1e3,hbarc/m*1e6))
# size of the matter-vacuum invariant for the two candidates, d = Dirac components: D 3, U 3, Q 6, L 2
B=16*mp.pi**2
for name,(mD,mU,mQ) in (("previous 45/300/45 TeV",(45e3,300e3,45e3)),("new 100/100/30 TeV",(100e3,100e3,30e3))):
    S=3*mD**4+3*mU**4+6*mQ**4+2*1100.0**4
    print("%s: sum d m^4/16pi^2 = %.3e GeV^4 (= %.1e x 2993)"%(name,S/B,S/B/2993))
# reheating shortfall
print("reheating: need .95-.98, free-fermion bound .00108 -> shortfall %.0f-%.0f"%(.95/.00108,.98/.00108))
# how finely must a bosonic partner cancel the fermion m^4 sum? (my framing; A's 64.37 keV definition not visible)
need=16*mp.pi**2*2993.0
print("cancellation needed: |STr m^4| <= 16pi^2*2993 = %.3e GeV^4"%need)
print("fraction of fermion sum left uncancelled: %.2e"%(need/(3*1e5**4+3*1e5**4+6*3e4**4+2*1100.0**4)))
for m,d,lab in ((3e4,6,"Q 30 TeV"),(1e5,6,"D+U 100 TeV")):
    print("%s: soft mass^2 split m_s with d*m^2*m_s^2*2 <= need -> m_s <= %.3e GeV ; linear split dm with 4 d m^3 dm <= need -> dm <= %.2e eV"%(lab,(need/(2*d*m**2))**.5,need/(4*d*m**3)*1e9))
