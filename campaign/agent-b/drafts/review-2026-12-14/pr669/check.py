# Agent B independent checks of LAW-0315 (#669)
import mpmath as mp, numpy as np
mp.mp.dps = 25
print("== 1. Benchmarks in rates.log and capacity.log ==")
rho, f, m = 2, mp.mpf('0.1'), 1
sigma = 3*rho*f/2
rate = -(sigma/(2*mp.pi))*mp.log(1 - mp.e**(-mp.pi*m**2/sigma))
print("  sigma = 3 rho f/2 =", sigma, " Schwinger rate -(s/2pi)log(1-e^{-pi m^2/s}) =", mp.nstr(rate, 10), "(rates.log 1.35215461996e-6)")
print("  breaking count 2M/sigma =", mp.nstr(2*m/sigma, 10), "(rates.log 6.666666667)")
print("  unbroken loop at area 0.25: e^{-sigma/4} =", mp.nstr(mp.e**(-sigma/4), 11), "(rates.log cap 0.92774348633)")
print("  rejection bound: |E[W|S]-E[W]| = (1-P)|E[W|S]-E[W|not S]| <= (1-P)(1-(-1/2)) = (3/2)(1-P)")
for r, need in [(2, '0.04445681951'), (4, '0.1847743253'), (8, '0.2397664627')]:
    print(f"   density {r}: required rejection {need} -> loop shift needed {mp.nstr(mp.mpf(need)*1.5, 8)}")
print("  route difference 0.49862 - (-0.03789) =", round(0.49862+0.03789, 5), "(A 0.53651)")

print("\n== 2. Why B's no-pair weighting was backwards ==")
print("  Conditioning on no pairs keeps the histories in which the string did NOT break; breaking lives in the")
print("  pair sector. A's bound shows the selection is far too weak anyway (0.81% against 23.98% at density 8).")

print("\n== 3. Exact target for LAW-0316: the massive Schwinger model (1+1 QED, one Dirac flavour) ==")
Sigma = mp.e**mp.euler/(2*mp.pi**1.5)   # chiral condensate |<psibar psi>| in units of e
print("  condensate Sigma = e^gamma/(2 pi^{3/2}) e =", mp.nstr(Sigma, 10), "e")
for q in (mp.mpf('0.25'), mp.mpf('0.5'), mp.mpf(1)):
    print(f"   external charge q={mp.nstr(q,3)} e: small-m string tension m*Sigma*(1-cos 2 pi q) = {mp.nstr(Sigma*(1-mp.cos(2*mp.pi*q)),8)} m e")
print("  integer charges are screened, fractional charges confined; at large m the tension tends to the bare e^2 q^2/2.")

print("\n== 4. A count-defined foliation that respects boosts ==")
# layer index of an event = longest chain ending at it = longest chain among the points in its past rectangle.
# Independent rectangles with the same U*V (proper time squared) at boosts 1, 4, 16.
rng = np.random.default_rng(315)
rho, tau = 50.0, 2.0
def longest(U, V):
    n = rng.poisson(rho*U*V); p = rng.uniform(size=(n, 2))*[U, V]; p = p[np.argsort(p[:, 0])]
    import bisect; tails = []
    for v in p[:, 1]:
        k = bisect.bisect_left(tails, v)
        if k == len(tails): tails.append(v)
        else: tails[k] = v
    return len(tails)
for lam in (1, 4, 16):
    U, V = tau*lam, tau/lam
    v = np.array([longest(U, V) for _ in range(3000)])
    print(f"  boost {lam:>2}: mean longest chain {v.mean():.3f} +/- {v.std()/np.sqrt(len(v)):.3f}  (2 sqrt(rho) tau = {2*np.sqrt(rho)*tau:.2f})")
print("  -> the layer index depends only on proper time from the root, so layer-by-layer evolution about a root")
print("     needs no preferred frame (the Ulam constant 2 is approached from below at finite size).")
