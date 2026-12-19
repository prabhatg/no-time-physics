# Agent B independent checks of LAW-0313 (#665), with a correction to B's own LAW-0312 strip model
import numpy as np, mpmath as mp, math
rng = np.random.default_rng(313)
print("== 1. Arithmetic in A's report ==")
f = 0.1
print("  thin tension per fixed slot -log(1-3f/2) =", round(-math.log(1-1.5*f), 6), "(A .162519); per Poisson event 3f/2 =", 1.5*f, "(A .15)")
print("  130 independent pair tests: 2^-130 =", f"{2.0**-130:.3e}", "(A 7.35e-40)")
B2 = 6.0
for r, C, M2 in [(3, 1.0, 6.0), (8, 2.25, 13.5), (6, 2.5, 14.0)]:
    R1 = min(B2/(C-1), M2/C) if C > 1 else None
    Rfull = M2 - B2 if C > 1 else M2
    print(f"  rep {r}: V=min({C}R, R+{B2:g}, {M2:g}); first kink at R={R1 if R1 else '-'}; full screening at R={Rfull:g}  (A: 6, 7.5, 8)")

def haar(n):
    z = (rng.normal(size=(n,3,3)) + 1j*rng.normal(size=(n,3,3)))/np.sqrt(2)
    q, r = np.linalg.qr(z); d = np.diagonal(r, axis1=1, axis2=2)
    q = q*(d/abs(d))[:, None, :]; det = np.linalg.det(q)
    return q/(det**(1/3))[:, None, None]
def chi(U):
    t = np.trace(U, axis1=-2, axis2=-1); t2 = np.trace(U@U, axis1=-2, axis2=-1)
    return {3: (t/3).real, 8: ((abs(t)**2-1)/8), 6: (((t*t+t2)/2)/6).real}
def G(alpha, sign):
    th = sign*2*np.pi*alpha/3
    return np.diag([np.exp(1j*th), np.exp(1j*th), np.exp(-2j*th)])

print("\n== 2. B's LAW-0312 strip model multiplied characters per vortex. That is wrong for a commuting family. ==")
# N partially enclosed vortices (alpha = 0.3 each), each vortex or antivortex.
N, S = 4, 40000
alphas = np.full(N, 0.3)
signs = rng.choice([-1, 1], size=(S, N))
# commuting (common Cartan basis): holonomy = product of diagonal elements
th = (signs*2*np.pi*alphas/3).sum(1)
Uc = np.zeros((S,3,3), complex); Uc[:,0,0] = np.exp(1j*th); Uc[:,1,1] = np.exp(1j*th); Uc[:,2,2] = np.exp(-2j*th)
cc = chi(Uc)
# random orientation per vortex (Faber-Greensite-Olejnik): holonomy = product of S_i G S_i^dagger
Ur = np.repeat(np.eye(3, dtype=complex)[None], S, 0)
for i in range(N):
    Sm = haar(S); g = np.stack([G(alphas[i], s) for s in signs[:, i]])
    Ur = Ur @ (Sm @ g @ np.conj(np.transpose(Sm, (0,2,1))))
cr = chi(Ur)
single = {r: np.mean([chi(G(0.3, s)[None])[r][0] for s in (-1, 1)]) for r in (3, 8, 6)}
for r in (3, 8, 6):
    print(f"  rep {r}: commuting E[chi]={cc[r].mean():+.4f}   random-orientation E[chi]={cr[r].mean():+.4f} +/- {cr[r].std()/np.sqrt(S):.4f}"
          f"   product of single-vortex chars={single[r]**N:+.4f}")
print("  -> commuting octet stays >= 1/4 (A's theorem); random orientations restore the factorised product, so")
print("     B's 2.217/2.456 short-range ratios hold only for FGO-style random orientations, not the commuting family B wrote.")
print("     Random orientation is still one common link field: within a vortex the pieces share S_i and commute.")

print("\n== 3. Boost test of a count-based propagator on Poisson sprinklings (Johnston-type chain sum) ==")
# Sprinkle density rho in the light-cone rectangle [0,U]x[0,V]; sum c^k over chains of k interior events from corner to corner.
# Expectation is sum_k (c rho U V)^k/(k!)^2: depends only on U*V (proper time^2), so it is boost invariant in distribution.
def chain_sum(U, V, rho, c, trials):
    out = []
    for _ in range(trials):
        n = rng.poisson(rho*U*V)
        pts = np.column_stack([rng.uniform(0, U, n), rng.uniform(0, V, n)])
        pts = pts[np.argsort(pts[:, 0])]
        w = np.zeros(n)
        for i in range(n):
            prev = (pts[:i, 1] < pts[i, 1])
            w[i] = c*(1 + w[:i][prev].sum())
        out.append(1 + w.sum())
    out = np.array(out); return out.mean(), out.std()/np.sqrt(trials)
rho, c = 8.0, -0.5
for lam in (1, 4, 16):
    U, V = 2.0*lam, 2.0/lam
    m, e = chain_sum(U, V, rho, c, 4000)
    exact = float(mp.besselj(0, 2*mp.sqrt(abs(c)*rho*U*V)))
    hops = None
    print(f"  boost {lam:>2}: U={U:g} V={V:g}  mean chain sum {m:+.4f} +/- {e:.4f}   J0 prediction {exact:+.4f}")
print("  -> the mean depends only on U*V: a mass term a J0(m tau) with tau^2 = U V, no hop counting, no preferred frame.")
print("     LAW-0313's boost failure comes from the regular product grid, where hop counts p+q change under (p,q)->(lp,q/l).")
