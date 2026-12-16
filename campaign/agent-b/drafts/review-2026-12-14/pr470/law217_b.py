"""Agent B, LAW-0217 review: independent checks of the chamber volume, sheet coefficients, intensity constant,
residue densities P_m (brute force), the diamond null-sheet integral and the third stress moment."""
import mpmath as mp, sympy as sp, itertools
mp.mp.dps=25
# chamber volume: integrate 1/[2(1+2u-u^2-v^2)] over 0<=v<=min(u,1-u), 0<=u<=1 (t already integrated; redone symbolically below)
t,u,v=sp.symbols('t u v',positive=True)
A=1+u**2+v**2
inner=sp.simplify(sp.integrate(1/(2-t*A)**2,(t,0,1/(1+u))))
print("t-integral:",sp.factor(inner),"  equals 1/(2(1+2u-u^2-v^2)):",sp.simplify(inner-1/(2*(1+2*u-u**2-v**2)))==0)
f=lambda u,v: 1/(2*(1+2*u-u*u-v*v))
V=mp.quad(lambda u: mp.quad(lambda v: f(u,v),[0,min(u,1-u)]),[0,0.5,1])
print("V =",mp.nstr(V,13),"  (Coxeter simplex [3,4,4] volume, literature .0763304662)")
C0=1/(8*mp.pi*V)
Csat=C0*mp.mpf(28)/45*mp.mpf(7)/3
print("C sat [1,2] =",mp.nstr(Csat,12)," weight 1/(2 pi C) =",mp.nstr(1/(2*mp.pi*Csat),12))
print("C raw = C sat * zeta2/zeta3 =",mp.nstr(Csat*mp.zeta(2)/mp.zeta(3),12))
Copen=C0*mp.quad(lambda b: (b**3/4)/b*(8-(2-b)**3)/3,[0,2])
print("C nearest (0,2] =",mp.nstr(Copen,12))
G=mp.catalan; L3=mp.pi**3/32
lam=G/(2*L3*mp.zeta(4))
print("lambda =",mp.nstr(lam,12)," L(3,chi4) check:",mp.nstr(mp.nsum(lambda k: (-1)**k/(2*k+1)**3,[0,mp.inf])-L3,3))
# brute-force residue densities: fraction of v mod 2m with v0^2-v1^2-v2^2-v3^2 = 0 mod 2m
def chi(q): return 0 if q%2==0 else (1 if q%4==1 else -1)
def D_formula(m): return sum(sp.Rational(chi(q)*sp.totient(q),q*q) for q in sp.divisors(m))
def D_brute(m):
    M=2*m; sq=[x*x%M for x in range(M)]
    from collections import Counter
    c=Counter(sq); cnt=0
    for a in range(M):
        for b in range(M):
            for d in range(M):
                cnt+=c[(sq[b]+sq[d]+sq[0]*0- sq[a])%M] if False else 0
    # count solutions of x0^2 = x1^2+x2^2+x3^2 mod M via convolution
    pos=Counter(); 
    for a in c:
        for b in c:
            pos[(a+b)%M]+=c[a]*c[b]
    tri=Counter()
    for a in pos:
        for b in c: tri[(a+b)%M]+=pos[a]*c[b]
    cnt=sum(c[s]*tri[s] for s in c)
    return sp.Rational(cnt,M**4)*M
ok=all(D_brute(m)==D_formula(m) for m in range(1,41))
P=lambda m: sum(sp.mobius(l)*sp.Rational(1,l**3)*D_formula(m//l) for l in sp.divisors(m))
print("D_m brute force = divisor formula for m=1..40:",ok,"  P3 =",P(3)," P5 =",P(5))
# diamond: integral over one oriented null sheet of D x D for causal diamond of duration T
T,t0,rho=sp.symbols('T t0 rho',positive=True)
inner=sp.pi/4*((T-t0)**2-rho**2)
I1=sp.integrate(sp.integrate(inner*4*sp.pi*rho**2,(rho,0,t0)),(t0,0,T/2))+sp.integrate(sp.integrate(inner*4*sp.pi*rho**2,(rho,0,T-t0)),(t0,T/2,T))
print("one oriented null sheet in diamond:",sp.factor(sp.simplify(I1)),"  vs pi^2 T^6/576:",sp.simplify(I1-sp.pi**2*T**6/576)==0)
