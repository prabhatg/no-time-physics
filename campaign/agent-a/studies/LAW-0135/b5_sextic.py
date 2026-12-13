# Agent B: does the supersymmetric cancellation survive at order F^6 (B^4 in the index split)?
import sympy as sp
x,y,E,B,al,m=sp.symbols('x y E B alpha m',positive=True)
def homog(expr,deg):
    ser=sp.series(sp.series(expr,x,0,deg+2).removeO(),y,0,deg+2).removeO()
    poly=sp.Poly(sp.expand(ser),x,y); return sum(c*x**i*y**j for (i,j),c in poly.terms() if i+j==deg)
def coeffs(q,pref,deg,mpow):
    # int s^deg e^{-m^2 s} / s^3 ds = Gamma(deg-2)/m^(2deg-4); e^deg
    e2=4*sp.pi*al
    L=sp.expand(pref*q.subs({x:B,y:E})*sp.gamma(deg-2)*e2**(deg//2)/m**(2*deg-4))
    S=(E**2-B**2)/2; P=E*B
    if deg==4:
        a,b=sp.symbols('a b'); t=a*S**2+b*P**2
    else:
        a,b=sp.symbols('a b'); t=a*S**3+b*S*P**2
    sol=sp.solve(sp.Poly(sp.expand(L-t),E,B).coeffs(),[a,b],dict=True)
    return sol[0][a],sol[0][b]
sp_=lambda d: coeffs(homog(x*sp.coth(x)*y*sp.cot(y),d),-1/(8*sp.pi**2),d,0)
sc_=lambda d: coeffs(homog(x/sp.sinh(x)*y/sp.sin(y),d),1/(16*sp.pi**2),d,0)
c1,c2=[sp.simplify(u+2*v) for u,v in zip(sp_(4),sc_(4))]
d1,d2=[sp.simplify(u+2*v) for u,v in zip(sp_(6),sc_(6))]
print("SQED F^4:",c1,c2,"  F^6:",d1,d2)
print("Dirac only F^6:",sp_(6)," scalar F^6:",sc_(6))
Bb=sp.symbols('b',positive=True); S0=-Bb**2/2
LS=1+2*c1*S0+3*d1*S0**2; LSS=2*c1+6*d1*S0; LPP=2*c2+2*d2*S0
split=sp.series(sp.sqrt(1+Bb**2*LPP/LS)-sp.sqrt(LS/(LS-Bb**2*LSS)),Bb,0,7).removeO()
print("SQED n_z-n_y to B^6:",sp.simplify(split))
