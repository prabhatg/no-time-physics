# Agent B independent checks of LAW-0316 (#671)
import mpmath as mp, numpy as np, bisect
mp.mp.dps = 20
print("== 1. Schwinger calibration against exact continuum values ==")
Sigma = mp.e**mp.euler/(2*mp.pi**1.5)
print("  condensate: A 14 sites 0.15885 vs infinite volume", mp.nstr(Sigma, 6), "-> deficit", mp.nstr(1-mp.mpf('0.15885')/Sigma, 3))
m = mp.mpf('0.02')
for q, a in [(mp.mpf('0.25'), '0.003091'), (mp.mpf('0.5'), '0.006350')]:
    t = m*Sigma*(1-mp.cos(2*mp.pi*q)); print(f"  q={q}: first-order tension {mp.nstr(t,6)} vs A {a}  (ratio {mp.nstr(mp.mpf(a)/t,5)})")
print("  integer string, heavy mass: breaking when (e^2/2) d = 2m, i.e. d = 4m ->", "m=1: d~4 (A: 3-5); m=2: d~8 (A: 7-9)")

print("\n== 2. Longest-chain clock bias is the known finite-size correction ==")
mu_TW = mp.mpf('-1.7710868074')   # mean of the Tracy-Widom GUE law
for rho, T, measured, label in [(128, 4, '3.68024', "A, diamond tau=4, rho=128"), (50, 2, None, "B LAW-0315 rectangle tau=2, rho=50")]:
    N = rho*T**2/2 if label.startswith("A") else rho*T**2
    EL = 2*mp.sqrt(N) + mu_TW*N**(mp.mpf(1)/6)
    est = EL/(2*mp.sqrt(N))*T
    print(f"  {label}: N={mp.nstr(N,6)}, E[L] ~ 2 sqrt(N) + mu_TW N^(1/6) = {mp.nstr(EL,6)} -> clock reads {mp.nstr(est,5)}"
          + (f" (A measured {measured})" if measured else " (B measured mean chain 24.52-24.57)"))
print("  -> correcting with E[L] = 2 sqrt(N) + mu_TW N^(1/6) (Baik-Deift-Johansson) removes most of the bias.")

print("\n== 3. Valence counting for link-based quantum degrees of freedom ==")
rng = np.random.default_rng(316)
def links_valence(n):
    p = rng.uniform(size=(n, 2)); p = p[np.argsort(p[:, 0])]
    indeg = np.zeros(n, int); outdeg = np.zeros(n, int)
    for j in range(n):
        # covers below j: predecessors i with no k strictly between
        pred = [i for i in range(j) if p[i, 1] < p[j, 1]]
        for i in pred:
            if not any(p[i, 0] < p[k, 0] < p[j, 0] and p[i, 1] < p[k, 1] < p[j, 1] for k in pred):
                indeg[j] += 1; outdeg[i] += 1
    inner = (p[:, 0] > 0.2) & (p[:, 0] < 0.8) & (p[:, 1] > 0.2) & (p[:, 1] < 0.8)
    return indeg[inner], outdeg[inner]
I, O = [], []
for _ in range(6):
    a, b = links_valence(300); I += list(a); O += list(b)
I, O = np.array(I), np.array(O)
print(f"  interior events: mean in-valence {I.mean():.3f}, out-valence {O.mean():.3f}; fraction with in = out: {np.mean(I==O):.3f}")
print(f"  distribution of out - in: {dict(zip(*np.unique(O-I, return_counts=True)))}")
print("  -> with a fixed dimension d per link, a vertex map d^in -> d^out is unitary only when in = out,")
print("     which fails at most events. Options: isometries for in <= out and CP maps otherwise (Markopoulou's")
print("     quantum causal histories), or link spaces whose dimensions are fixed by the order.")

print("\n== 4. Integer flux helps dimensions but not exact local energy conservation ==")
import itertools
def shell(k, E, R=3):
    return sum(1 for n in itertools.product(range(-R, R+1), repeat=k) if sum(x*x for x in n) == E)
for k, l in [(2, 3), (3, 5), (4, 4)]:
    print(f"  in={k}, out={l}: flux configurations with sum n^2 = 1: {shell(k,1)} vs {shell(l,1)};  = 2: {shell(k,2)} vs {shell(l,2)}")
print("  -> link flux spaces are all infinite-dimensional, so a vertex unitary can exist, but an exactly")
print("     energy-preserving one needs equal energy-shell sizes, which fail whenever in != out.")
