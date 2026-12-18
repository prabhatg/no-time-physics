# Agent B checks for LAW-0302 (#642). Independent of A's series: direct Bessel quadrature (mpmath). Numerical unless stated.
import mpmath as mp, sympy as sp
mp.mp.dps = 20
a = mp.pi/24; D = mp.sqrt(6)/4
c = mp.sqrt(6)/(2*mp.pi)          # A's c (LAW-0302 notation) ; check it equals LAW-0301's log coefficient
U = mp.mpf('0.344043410837')
print("c = sqrt6/(2pi) =", mp.nstr(c, 12), " (LAW-0301 c = 0.389848400617)")

def x1(w, signed):
    w = mp.mpc(w); rw = mp.sqrt(w)
    P = (lambda v: 3-4*v) if signed else (lambda v: 1)
    f = lambda t: t**2*mp.besselk(1, t*rw)*mp.exp(-a*t**4)*P(a*t**4)
    return 2/mp.sqrt(6*w)*mp.quad(f, [0, 0.5, 1, 1.5, 2, 3, 4, 6])
F = lambda x: D + x + c*mp.log(1+U*x)
xr = lambda z, r, s: x1(z/r**2, s)/r**2

print("== 1. Spot values vs A's spectrum.log (r=1)")
for s in [False, True]:
    print(" signed" if s else " links ", "x(10) =", mp.nstr(xr(10,1,s).real, 10), " z(F-D) at 10 =", mp.nstr(10*(F(xr(10,1,s))-D).real, 10))

print("== 2. Signed threshold from the timelike lip")
lipIm = lambda t: x1(mp.mpc(-t, mp.mpf('1e-30')), True).imag
t1 = mp.findroot(lipIm, 1.51); A_ = -x1(mp.mpc(-t1, mp.mpf('1e-30')), True).real
q = mp.findroot(lambda q: D - q + c*mp.log(1-U*q), 0.53)
print(" t1 =", mp.nstr(t1, 12), " A =", mp.nstr(A_, 12), " q =", mp.nstr(q, 12), " r_c = sqrt(A/q) =", mp.nstr(mp.sqrt(A_/q), 12))
t2 = mp.findroot(lipIm, 13.6); print(" t2 =", mp.nstr(t2, 12), " -Re x1 =", mp.nstr(-x1(mp.mpc(-t2, mp.mpf('1e-30')), True).real, 12))
print(" class bound D/(1+cU/(1-UD)) =", mp.nstr(D/(1+c*U/(1-U*D)), 12))
# direct: does G = F(x_r) have an upper-half-plane zero just below/above r_c?  solve x_r(z) = -q from a seed
for r in [1.5, 1.68, 1.70, 2.0]:
    try:
        w = mp.findroot(lambda w: x1(w, True) + q*r**2, mp.mpc(-t1, 0.05))
        print(f" r={r}: inverse pole at w={mp.nstr(w,8)}, Im w {'>0 (growing)' if w.imag>1e-12 else '<=0'}")
    except Exception as e:
        print(f" r={r}: no off-axis root from seed ({type(e).__name__})")

print("== 3. Band of spacelike positivity for the signed kernel: largest z with z(F-D) >= 1")
for r in [2, 4, 8, 16]:
    zs = [mp.mpf(r)**2*k for k in [0.25,0.5,1,2,3,4,6,8,12,16]]
    vals = [(z, (z*(F(xr(z, r, True))-D)).real) for z in zs]
    ok = [z for z, v in vals if v >= 1]
    edge = None
    for (z0, v0), (z1, v1) in zip(vals, vals[1:]):
        if v0 >= 1 > v1:
            edge = mp.findroot(lambda z: (z*(F(xr(z, r, True))-D)).real - 1, (z0, z1), solver='anderson'); break
    print(f" r={r}: z(F-D) at z=r^2: {mp.nstr(vals[2][1],6)}; band edge z_max = {mp.nstr(edge,6) if edge else None}"
          + (f" = {mp.nstr(edge/r**2,5)} r^2, momentum {mp.nstr(mp.sqrt(edge),5)}/l_k" if edge else ""))

print("== 4. Timelike spectral sign for the signed kernel at r=4: rho(s) = -Im G(-s+i0)/pi, G = 1/F? (A's G=F(X))")
neg = []
for s in mp.linspace(0.05, 64, 128):
    Gs = F(xr(mp.mpc(-s, mp.mpf('1e-30')), 4, True))
    if -Gs.imag/mp.pi < 0: neg.append(float(s))
print(f" rho<0 on {len(neg)}/128 points" + (f", from s={neg[0]:.3f} to {neg[-1]:.3f}" if neg else ""))

print("== 5. Spatial overlap of two diamonds (height T, centres d apart): exact")
h, d, T = sp.symbols('h d T', positive=True)
V = sp.pi/6*sp.integrate((4*h+d)*(2*h-d)**2, (h, d/2, T/2))
ratio = sp.factor(sp.simplify(V/(sp.pi*T**4/24)))
print(" overlap/volume =", ratio, " ; A's (1-x)^3(1+x) with x=d/T:", sp.simplify(ratio - ((1-d/T)**3*(1+d/T))) == 0)
print(" fourth-root clock after keeping half the events: 2^(-1/4) =", mp.nstr(mp.mpf(2)**(-0.25), 8), "-> bias", mp.nstr(1-mp.mpf(2)**(-0.25), 4))
