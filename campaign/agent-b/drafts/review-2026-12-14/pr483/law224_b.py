# Agent B independent checks of LAW-0223 (#482) and LAW-0224 (#483), plus the statistical proposals.
import mpmath as mp, sympy as sp, itertools
mp.mp.dps = 30
print("== LAW-0223 shear ceiling, zero mass ==")
a = lambda y: (1-y**2)/4
gE2 = lambda c: mp.expint(2,c) - 4*mp.expint(2,c/4) + 3
def N_of(w, vec=False):
    f = lambda y: w(y)*gE2(a(y)) - ((mp.e1(a(y)) - mp.e1(a(y)/4))/2 if vec else 0)
    return mp.quad(f, [0, 1])
Ns = N_of(lambda y: y**2)
Nd = N_of(lambda y: 1-2*y**2)
Nv = N_of(lambda y: y**2-2, vec=True)
print("N scalar, Dirac, vector:", mp.nstr(Ns,12), mp.nstr(Nd,12), mp.nstr(Nv,12))
ps, pd = Ns/(mp.mpf(1)/3), Nd/(mp.mpf(1)/3)
print("p minimal scalar, Dirac:", mp.nstr(ps,12), mp.nstr(pd,12), " Dirac/scalar =", mp.nstr(pd/ps,8))
target = mp.mpf('0.44392331348')
xi_eq = (1 - ps/target)/6
print("xi for exact equality:", mp.nstr(xi_eq,12), " de Sitter shift (12xi-2)H^2 =", mp.nstr(12*xi_eq-2,12))
print("p at xi=.1146196:", mp.nstr(ps/(1-6*mp.mpf('0.1146196')),12))
def p_mix(ns, nd, nv):
    B = (ns + nd - 2*nv)/mp.mpf(3)
    return (ns*Ns + nd*Nd + nv*Nv)/B, B
print("5 scalars + 1 Dirac + 1 Maxwell: p, B =", [mp.nstr(x,12) for x in p_mix(5,1,1)])
for name, c in [("SM (2 complex scalars, 22.5 Dirac, 12 vectors)", (2, 22.5, 12)),
                ("SM + 3 right-handed neutrinos (24 Dirac)", (2, 24, 12))]:
    p, B = p_mix(*c); print(name, ": B =", mp.nstr(B,6), " p =", mp.nstr(p,8))
hits = []
for ns, nd, nv in itertools.product(range(0, 13), range(0, 13), range(0, 7)):
    if ns + nd - 2*nv <= 0: continue
    p, B = p_mix(ns, nd, nv)
    if abs(p/target - 1) < 0.01: hits.append((ns+nd+nv, ns, nd, nv, float(p)))
hits.sort()
print("smallest contents within 1% (scalars, Dirac, vectors, p):", [h[1:] for h in hits[:8]])
print("all with nv=0 within 1%:", [h[1:] for h in hits if h[3]==0][:6])

print("== LAW-0223 direct amplitude A=1/(b(1) sqrt W) ==")
for name, b in [("a=1-x/2", lambda x: 1/(1-x/2)), ("b=1+x-x^2", lambda x: 1+x-x**2)]:
    W = 6*mp.quad(lambda t: t*(1-t)/b(t)**4, [0,1])
    print(name, "A =", mp.nstr(1/(b(1)*mp.sqrt(W)),10))
print("== LAW-0223 closure constant: (.1-c)/R with b''/b = 4 pi G b^2 |B'|^2 ==")
G, m, q, bb, Bp, d = sp.symbols('G m q b Bp d', positive=True)
ratio = (2*(4*sp.pi*G*bb**2*Bp**2)*d**2/525) / (q**2*bb**2*Bp**2*d**2/(12*m**2))
print("G m^2/q^2 = ", sp.simplify(G*m**2/q**2 / ratio), "* (.1-c)/R")
print("== LAW-0223 vacuum tail ==")
print("P(Z > .721) =", mp.nstr(1-mp.ncdf(mp.mpf('0.721')),6), "; P(Z > .7209) =", mp.nstr(1-mp.ncdf(mp.mpf('0.7209')),6))

print("== LAW-0224 pair deficit g(t) ==")
t, z = sp.symbols('t z')
W = lambda tt: sp.integrate(6*z*(1-z)*(1-tt*z**2)**4, (z,0,1))
Wt = sp.expand(W(t))
u = sp.symbols('u')
Wu = sp.expand(W(u))
num = sp.integrate(sp.expand(2*z**3*(1-z)*(1-t*z**2)**4*Wu.subs(u, t*z**2)), (z,0,1))
g = sp.Rational(1,10) - num/Wt**2
print("g(t) series:", sp.series(g, t, 0, 3))
print("== LAW-0224 visible variance and sharp endpoints (high setting, d=1/2, s=3/4, H=1/2, K=1) ==")
K, H, s, dd = 1, mp.mpf(1)/2, mp.mpf(3)/4, mp.mpf(1)/2
tt = s*dd**2
S = lambda zz: 4*tt + 12*tt**2*zz**2
J = lambda zz: mp.quad(lambda uu: mp.sqrt(S(uu)), [0, zz])
Bz = lambda zz: (mp.sqrt(4*s/K-H)*dd*zz, mp.sqrt(3/mp.mpf(K))*s*(dd*zz)**2)
def var_on(f, l, r):
    m1 = mp.quad(f, [l, r])/(r-l); m2 = mp.quad(lambda x: f(x)**2, [l, r])/(r-l); return m2 - m1**2
def bound_on(l, r):
    VB = var_on(lambda x: Bz(x)[0], l, r) + var_on(lambda x: Bz(x)[1], l, r)
    return var_on(J, l, r)/VB
P = lambda t_: t_/3 + 4*t_**2/15
VB = var_on(lambda x: Bz(x)[0], 0, 1) + var_on(lambda x: Bz(x)[1], 0, 1)
print("V =", mp.nstr(VB,12), " P(t)-H d^2/12 =", mp.nstr(P(tt)-H*dd**2/12,12))
print("whole pulse bound:", mp.nstr(bound_on(0,1),9))
for frac in [mp.mpf(1)/2, mp.mpf(1)/4, mp.mpf(1)/16, mp.mpf(1)/256]:
    print("rightmost", mp.nstr(frac,6), "bound:", mp.nstr(bound_on(1-frac,1),9))
print("pointwise infimum at z=1:", mp.nstr(S(1)/(Bz(1) and (4*tt-H*dd**2+12*tt**2)),10), " 75/67 =", mp.nstr(mp.mpf(75)/67,10))
print("== LAW-0224 switched estimator ==")
tl, th = mp.mpf(1)/16, mp.mpf(3)/16
Vl, Vh = P(tl)-H*dd**2/12, P(th)-H*dd**2/12
print("fixed hidden flux:", mp.nstr((P(th)-P(tl))/(Vh-Vl),10))
print("hidden flux +1/4 at high only:", mp.nstr((P(th)-P(tl))/(Vh-dd**2/48-Vl),10))
Vr = lambda t_: (4*t_-H*dd**2)/48 + 4*t_**2/15
print("midpoint reversal both settings:", mp.nstr((P(th)-P(tl))/(Vr(th)-Vr(tl)),10))

print("== Proposal: U-statistic variance of the comparability fraction in a flat 4D diamond ==")
tv, r = sp.symbols('tv r', real=True)
p_x = (((1-tv)**2-r**2)**2 + ((1+tv)**2-r**2)**2)/16
wgt = r**2
def diamond_int(f):
    return sp.integrate(sp.integrate(f*wgt, (r, 0, 1-tv)), (tv, 0, 1))*2
vol = diamond_int(sp.Integer(1))
Ep = sp.simplify(diamond_int(p_x)/vol); Ep2 = sp.simplify(diamond_int(sp.expand(p_x**2))/vol)
zeta1 = sp.nsimplify(Ep2 - Ep**2)
print("E p(x) =", Ep, "  zeta1 = Var p(x) =", zeta1, "=", sp.N(zeta1, 10))
cc = float(Ep); z1 = float(zeta1)
print("sd of c-hat ~ 2 sqrt(zeta1)/sqrt(N) = %.6f/sqrt(N)" % (2*z1**0.5))
print("independent-pair equivalent: N_pairs_eff = N * c(1-c)/(4 zeta1) = %.4f N" % (cc*(1-cc)/(4*z1)))
print("LAW-0224 Hoeffding width (2/sqrt(m/2), prob 2e^-8 ~ 3.9 sd) as 1-sd equivalent: %.4f/sqrt(m)" % (2*2**0.5/3.9))
print("variance ratio Hoeffding/CLT at equal coverage: %.2f" % ((2*2**0.5/3.9)/(2*z1**0.5))**2)
print("== Corrections to the Hoeffding comparison and the hidden-scalar count ==")
zt = float(mp.sqrt(2)*mp.erfinv(1-2*mp.e**-8))
print("two-sided tail 2e^-8 corresponds to %.3f sd" % zt)
print("Hoeffding 1-sd equivalent: %.4f/sqrt(m); variance ratio to CLT at m=N: %.1f, at m=N/2: %.1f" % (2*2**0.5/zt, ((2*2**0.5/zt)/0.2)**2, 2*((2*2**0.5/zt)/0.2)**2))
for name, (ns0, nd0, nv0) in [("SM", (2, 22.5, 12)), ("SM+3 nuR", (2, 24, 12))]:
    Ntot = ns0*Ns + nd0*Nd + nv0*Nv; Bc = ns0 + nd0 - 2*nv0
    n = (3*Ntot - target*Bc)/(target - 3*Ns)
    print(name, ": extra minimal complex scalars needed to reach the shear target =", mp.nstr(n,6))
