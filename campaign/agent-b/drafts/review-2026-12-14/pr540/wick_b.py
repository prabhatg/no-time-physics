# Agent B: (1) Monte Carlo check of A's Gaussian identities; (2) peak-band saturation;
# (3) the coherent standing wave is the fastest-growing two-field mode at k = mu/2.
import numpy as np, sympy as sp
rng=np.random.default_rng(7); N=4_000_000
def iso(var,n): return rng.normal(0,np.sqrt(var/3),(n,3))
# (1) independent isotropic E,B with <E^2>=Ev, <B^2>=Bv
Ev,Bv=2.0,0.7; E=iso(Ev,N); B=iso(Bv,N); S=(E*B).sum(1)
print('<S^2>/(EB/3)=%.4f  <S^4>/(5(EB)^2/9)=%.4f'%((S**2).mean()/(Ev*Bv/3),(S**4).mean()/(5*(Ev*Bv)**2/9)))
# (2) peak band of the tachyonic instability: growth rate = k, so E_i = -lam_i B_i pointwise.
# helicity fields 1 (lam=+1) and 2 (lam=-1), independent Gaussian, equal power b
b=1.0; B1=iso(b,N); B2=iso(b,N); E1=-B1; E2=+B2
Ep=(E1+E2)/np.sqrt(2); Em=(E1-E2)/np.sqrt(2); Bp=(B1+B2)/np.sqrt(2); Bm=(B1-B2)/np.sqrt(2)
Mx=(Ep*Bm).sum(1)+(Em*Bp).sum(1); Sp=(Ep*Bp).sum(1); Sm=(Em*Bm).sum(1)
print('Mx == -(B1^2+B2^2):',np.allclose(Mx,-((B1**2).sum(1)+(B2**2).sum(1))))
print('S+ == (B2^2-B1^2)/2:',np.allclose(Sp,((B2**2).sum(1)-(B1**2).sum(1))/2), ' S- == S+:',np.allclose(Sm,Sp))
print('<Mx>^2/(12<S^2>) = %.4f   (A\'s Wick inequality saturated if 1)'%(Mx.mean()**2/(12*(Sp**2).mean())))
# energy check: E,B total energies per species; 4 E B vs <Mx>^2
Etot=((Ep**2).sum(1).mean()); Btot=((Bp**2).sum(1).mean())
print('<Mx>^2/(4 E B) = %.4f'%(Mx.mean()**2/(4*Etot*Btot)))
# local imbalance: relative RMS of S+ against |<Mx>|
print('RMS(S+)/|<Mx>| = %.4f  (exact 1/sqrt(12)=%.4f)'%(np.sqrt((Sp**2).mean())/abs(Mx.mean()),1/np.sqrt(12)))
# (3) symbolic: two-field Maxwell with mixed axial drive, standing ansatz
t,z,k,mu=sp.symbols('t z k mu',real=True); s=sp.Symbol('s')
a=sp.Function('a')(t); gf=sp.Function('g')(t)
# E+ = x cos kz a, B+ = -s y sin kz g, E- = -y sin kz g, B- = s x cos kz a  (so B+ = s E-, B- = s E+)
Ep=sp.Matrix([sp.cos(k*z)*a,0,0]); Bp=sp.Matrix([0,-s*sp.sin(k*z)*gf,0])
Em=sp.Matrix([0,-sp.sin(k*z)*gf,0]); Bm=sp.Matrix([s*sp.cos(k*z)*a,0,0])
def curl(F): return sp.Matrix([-sp.diff(F[1],z),sp.diff(F[0],z),0])
# Faraday dB/dt = -curl E ; Ampere dE/dt = curl B - mu*B_other (mixed coupling, sign convention)
eqs=list(sp.diff(Bp,t)+curl(Ep))+list(sp.diff(Bm,t)+curl(Em))+list(sp.diff(Ep,t)-curl(Bp)+mu*Bm)+list(sp.diff(Em,t)-curl(Bm)+mu*Bp)
eqs=[sp.simplify(e.subs(s**2,1)) for e in eqs if sp.simplify(e)!=0]
gam=sp.Symbol('gamma'); A0=sp.Symbol('A0')
sol=None
for sv in (1,-1):
    sub={a:A0*sp.exp(gam*t), gf:-sv*A0*sp.exp(gam*t), s:sv}
    res=[sp.simplify((e.subs(sub).doit()/ (A0*sp.exp(gam*t)))) for e in eqs]
    res=[sp.expand(sp.simplify(r/ (sp.cos(k*z) if r.has(sp.cos(k*z)) else sp.sin(k*z)))) for r in res]
    print('s=%d residuals:'%sv, set(res), '-> solve:', sp.solve(res,[gam,k],dict=True))
print('S+ = E+.B+ =',sp.simplify((Ep.T*Bp)[0]),';  S- =',sp.simplify((Em.T*Bm)[0]),';  Mx =',sp.simplify((Ep.T*Bm+Em.T*Bp)[0]))
