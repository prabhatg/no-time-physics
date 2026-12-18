# Agent B checks for LAW-0310 (#659). numpy/mpmath/sympy; exact where stated.
import numpy as np, mpmath as mp, sympy as sp, itertools
print("== 1. Three-event interval census and the U(1) ceiling")
# interior points of a 1+1 interval: order = permutation pi (u-rank i, v-rank pi[i]); all 6 equally likely
def covers(pts):
    n = len(pts); prec = lambda a, b: pts[a][0] < pts[b][0] and pts[a][1] < pts[b][1]
    return [(a, b) for a in range(n) for b in range(n) if prec(a, b) and not any(prec(a, c) and prec(c, b) for c in range(n))]
kinds = {}
for perm in itertools.permutations(range(3)):
    pts = [(-1, -1)] + [(i, perm[i]) for i in range(3)] + [(9, 9)]      # bottom x, three interior, top y
    cov = covers(pts); E, V = len(cov), len(pts)
    cyc = E - V + 1                                                    # independent cycles of the cover graph
    kinds[perm] = (E, cyc)
    print(f" perm {perm}: covers {E}, independent loops {cyc}")
b = mp.findroot(lambda bb: mp.besseli(1, bb)/mp.besseli(0, bb) - mp.mpf('0.805'), 2.9)
r = mp.besseli(1, b)/mp.besseli(0, b)
num = mp.quad(lambda x: mp.quad(lambda y: mp.cos(x-y)*mp.exp(b*(mp.cos(x)+mp.cos(y)+mp.cos(x-y))), [-mp.pi, mp.pi]), [-mp.pi, mp.pi])
den = mp.quad(lambda x: mp.quad(lambda y: mp.exp(b*(mp.cos(x)+mp.cos(y)+mp.cos(x-y))), [-mp.pi, mp.pi]), [-mp.pi, mp.pi])
s = num/den
print(f" beta = {mp.nstr(b,6)} (A: 2.93419), r = {mp.nstr(r,6)}, n=2 mean (1+r)/2 = {mp.nstr((1+r)/2,6)} (target .95^2 = .9025)")
print(f" s = {mp.nstr(s,8)};  W3 = (1+2r+s)/6 = {mp.nstr((1+2*r+s)/6,6)} (A: .581301); ceiling 4/6 = {4/6:.6f}; target .95^3 = {0.95**3:.6f}")
print("== 2. Strict plaquette moment k = int (1-d)(1-e)(d+e)^2/4 = 5/144; leading coefficient 12k = 5/12")
d, e = sp.symbols('d e'); k = sp.integrate((1-d)*(1-e)*(d+e)**2/4, (d,0,1), (e,0,1)); print(" k =", k, " 12k =", 12*k)
print("== 3. SU(3) characters for the two jump models (exact)")
w = sp.exp(2*sp.pi*sp.I/3)
def chars(diag):
    t = sum(diag); t2 = sum(x**2 for x in diag)
    c3 = t; c8 = sp.simplify(t*sp.conjugate(t) - 1); c6 = sp.simplify((t**2 + t2)/2)   # Sym^2
    return [sp.nsimplify(sp.simplify(c)) for c in (c3, c8, c6)]
J = [1, -1, -1]; Dm = [1, sp.I, -sp.I]
A_avg = [sp.simplify((x+y)/2) for x, y in zip(chars(J), chars(Dm))]
B_avg = [sp.simplify(sum(chars([c*x for x in Dm])[i] for c in [1, w, w**2])/3) for i in range(3)]
print(" model A <chi3,chi8,chi6> =", A_avg, "  model B =", B_avg)
for name, av in [("A", A_avg), ("B", B_avg)]:
    # q_R = 1 - p + p*avg/d_R ; sigma_R = rho(1-q_R) = rho p (1 - avg/d_R) ; ratio to sigma_3 = rho p
    rat = [sp.simplify(1 - av[i]/dR) for i, dR in enumerate([3, 8, 6])]
    print(f"  model {name}: sigma3:sigma8:sigma6 = {rat}  -> sextet loop at sigma3 A = 1: exp(-{rat[2]}) = {float(sp.exp(-rat[2])):.6f}")
print(" Casimir ratios C8/C3 = 9/4, C6/C3 = (10/3)/(4/3) =", sp.Rational(10,3)/sp.Rational(4,3))
print("== 4. Size of the finite-density correction 9 sigma3/(8 rho) relative to Casimir, if l is the Planck length")
sig = 0.44**2                     # GeV^2, string tension ~ (440 MeV)^2
lP = 1.616e-35/1.973e-16          # Planck length in GeV^-1
print(f" sigma3 * l^2 = {sig*lP**2:.2e}  -> relative correction ~ {9/8*sig*lP**2/(9/4):.1e}")
print("== 5. Is the 1+1 cover graph planar in light-cone coordinates? (count crossing cover segments)")
rng = np.random.default_rng(3)
def cross(p1, p2, p3, p4):
    def o(a, b, c): return np.sign((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]))
    return o(p1,p2,p3)*o(p1,p2,p4) < 0 and o(p3,p4,p1)*o(p3,p4,p2) < 0
for n in [200, 800]:
    tot = 0; ncov = 0
    for rep in range(3):
        u, v = rng.random(n), rng.random(n)
        P = (u[None,:] < u[:,None]) & (v[None,:] < v[:,None]); Pi = P.astype(np.int32)
        C = P & ((Pi @ Pi) == 0); idx = np.argwhere(C)   # (i, j): j covered by i
        segs = [((u[j], v[j]), (u[i], v[i])) for i, j in idx]; ncov += len(segs)
        for (a, bb), (c, dd) in itertools.combinations(segs, 2):
            if len({a, bb, c, dd}) == 4 and cross(a, bb, c, dd): tot += 1
    print(f" n={n}: covers {ncov/3:.0f} per sample, crossing pairs {tot} over 3 samples")
