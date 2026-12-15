"""Agent B idea note 2: time and distance from one chain count.
Clock = longest chain between two events in a Poisson sprinkling (density 1, so the discreteness length l = 1).
Measures (a) clock noise std(L) ~ N^(chi/d), (b) transverse wander of the chain ~ T^zeta, in d = 2, 3, 4.
Then an order-only spacelike distance in 1+1 and its triangle inequality.  NumPy only."""
import bisect, math, sys, time
import numpy as np

rng = np.random.default_rng(20261215)


def lis_len(v):
    tails = []
    for x in v:
        k = bisect.bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


print("== 1. 1+1 dimensions, exact longest increasing subsequence ==")
Ns2 = [1000, 4000, 16000, 64000]
sd2 = []
for N in Ns2:
    trials = 400 if N <= 4000 else (150 if N == 16000 else 60)
    Ls = []
    for _ in range(trials):
        n = rng.poisson(N)
        u = rng.random(n); v = rng.random(n)
        Ls.append(lis_len(v[np.argsort(u)]))
    Ls = np.array(Ls, float)
    sd2.append(Ls.std(ddof=1))
    print(f"  N={N:6d} trials={trials:3d} mean/sqrt(N)={Ls.mean()/math.sqrt(N):.4f} (->2)  sd/N^(1/6)={Ls.std(ddof=1)/N**(1/6):.4f}")
s = np.polyfit(np.log(Ns2), np.log(sd2), 1)[0]
print(f"  sd ~ N^{s:.3f}; chi = 2*{s:.3f} = {2*s:.3f} (exact 1/3: Baik-Deift-Johansson)")


def sprinkle_diamond(d, N):
    """Poisson points with density 1 in the causal diamond from (0,0) to (T,0), volume N."""
    vol_unit = {2: 0.5, 3: math.pi / 12, 4: math.pi / 24}[d]   # diamond of height 1
    T = (N / vol_unit) ** (1 / d)
    n = rng.poisson(N)
    pts = []
    need = n
    while need > 0:
        m = 3 * need + 100
        t = rng.random(m) * T
        x = (rng.random((m, d - 1)) * 2 - 1) * (T / 2)
        r = np.linalg.norm(x, axis=1)
        ok = (r < t) & (r < T - t)
        pts.append(np.column_stack([t[ok], x[ok]]))
        need -= ok.sum()
    P = np.vstack(pts)[:n]
    P = P[np.argsort(P[:, 0])]
    return T, P


def longest_chain(P, T):
    """DP over time order, with the two tips (0,0) and (T,0) included.  Returns length and the chain."""
    n = len(P)
    t = P[:, 0]; X = P[:, 1:]
    L = np.ones(n, int)      # chain length from bottom tip, counting the tip
    par = -np.ones(n, int)
    for i in range(n):
        if i:
            dt = t[i] - t[:i]
            dx2 = ((X[:i] - X[i]) ** 2).sum(1)
            pre = dt * dt > dx2
            if pre.any():
                idx = np.nonzero(pre)[0]
                j = idx[np.argmax(L[idx])]
                L[i] = L[j] + 1
                par[i] = j
    # top tip: every point in the diamond precedes it
    k = int(np.argmax(L))
    chain = []
    while k >= 0:
        chain.append(k)
        k = par[k]
    return L.max() + 1, chain[::-1]


def run(d, Ns, trials):
    print(f"\n== {2 if d==3 else 3 if d==4 else 1}+1 ... d = {d} spacetime dimensions ==")
    sds, wands, Ts = [], [], []
    for N, tr in zip(Ns, trials):
        Ls, ws = [], []
        t0 = time.time()
        for _ in range(tr):
            T, P = sprinkle_diamond(d, N)
            L, ch = longest_chain(P, T)
            Ls.append(L)
            C = P[ch]
            # transverse distance from the straight worldline at the chain element nearest mid-time
            k = np.argmin(abs(C[:, 0] - T / 2))
            ws.append(np.linalg.norm(C[k, 1:]))
        Ls = np.array(Ls, float); ws = np.array(ws)
        sds.append(Ls.std(ddof=1)); wands.append(np.sqrt((ws**2).mean())); Ts.append(T)
        print(f"  N={N:6d} T={T:8.2f} trials={tr:4d} mean L/T={Ls.mean()/T:.4f}  sd(L)={Ls.std(ddof=1):.4f}"
              f"  rms wander={wands[-1]:.3f}  ({time.time()-t0:.0f}s)")
    chi = np.polyfit(np.log(Ts), np.log(sds), 1)[0]
    zeta = np.polyfit(np.log(Ts), np.log(wands), 1)[0]
    # local slopes from the two largest sizes
    chi2 = math.log(sds[-1] / sds[-2]) / math.log(Ts[-1] / Ts[-2])
    zeta2 = math.log(wands[-1] / wands[-2]) / math.log(Ts[-1] / Ts[-2])
    print(f"  fitted clock-noise exponent chi = {chi:.3f} (last pair {chi2:.3f});  wander exponent zeta = {zeta:.3f} (last pair {zeta2:.3f})")
    print(f"  KPZ scaling relation chi = 2 zeta - 1 gives {2*zeta-1:.3f}")
    return chi, zeta, sds[-1] / Ts[-1] ** chi, wands[-1] / Ts[-1] ** zeta


res = {}
res[2] = run(2, [256, 1024, 4096], [300, 200, 100])
res[3] = run(3, [512, 2048, 8192], [300, 150, 60])
res[4] = run(4, [512, 2048, 8192, 16384], [300, 150, 60, 30])

print("\n== 3. Order-only distance in 1+1 (Rideout-Wallden naive distance) ==")
# big sprinkling, density 1 in light-cone coordinates (u,v) on a square; spacelike pairs on t = const
S = 400.0
n = rng.poisson(S * S)
U = rng.random(n) * S; V = rng.random(n) * S
order = np.argsort(U); U = U[order]; V = V[order]
mL = math.sqrt(2)          # mean chain length per unit proper time at density 1 (L ~ 2 sqrt(area), area = tau^2/2)


def chain_between(u0, v0, u1, v1):
    sel = (U > u0) & (U < u1) & (V > v0) & (V < v1)
    return lis_len(V[sel]) + 1   # +1 for the end element


def nearest(u, v, past):
    if past:
        sel = np.nonzero((U < u) & (V < v) & (U > u - 6) & (V > v - 6))[0]
        dist = (u - U[sel]) * (v - V[sel])
    else:
        sel = np.nonzero((U > u) & (V > v) & (U < u + 6) & (V < v + 6))[0]
        dist = (U[sel] - u) * (V[sel] - v)
    return sel[np.argsort(dist)[:6]]


def odist(x, y):
    (ux, vx), (uy, vy) = x, y
    lo_u, lo_v = min(ux, uy), min(vx, vy)
    hi_u, hi_v = max(ux, uy), max(vx, vy)
    best = 10**9
    for p in nearest(lo_u, lo_v, True):
        for q in nearest(hi_u, hi_v, False):
            best = min(best, chain_between(U[p], V[p], U[q], V[q]) + 1)
    return best / mL


t0 = S / math.sqrt(2)      # time coordinate of the square's centre
rows = []
viol = 0; tri = 0
for d_true in [10, 20, 40, 80]:
    ests = []
    for _ in range(40):
        x0 = rng.uniform(-60, 60)
        a = (t0, x0); b = (t0, x0 + d_true)
        to_uv = lambda p: ((p[0] + p[1]) / math.sqrt(2), (p[0] - p[1]) / math.sqrt(2))
        ests.append(odist(to_uv(a), to_uv(b)))
    ests = np.array(ests)
    print(f"  true distance {d_true:3d}: order-only estimate mean {ests.mean():7.2f}  ratio {ests.mean()/d_true:.3f}  sd {ests.std(ddof=1):.2f}")
for _ in range(60):
    x0 = rng.uniform(-60, 0); d1 = rng.uniform(10, 40); d2 = rng.uniform(10, 40)
    to_uv = lambda p: ((p[0] + p[1]) / math.sqrt(2), (p[0] - p[1]) / math.sqrt(2))
    A = to_uv((t0, x0)); B = to_uv((t0, x0 + d1)); C = to_uv((t0, x0 + d1 + d2))
    tri += 1
    if odist(A, C) > odist(A, B) + odist(B, C) + 1e-9:
        viol += 1
print(f"  triangle inequality d(A,C) <= d(A,B) + d(B,C) on collinear triples: {tri-viol}/{tri} hold")

print("\n== 4. Physical sizes, l = discreteness length (taken = Planck length 1.616e-35 m) ==")
l = 1.616e-35
for d in (2, 4):
    chi, zeta, a_c, a_w = res[d]
    for name, tau in [("1 s of flight (3.0e8 m)", 2.998e8), ("blazar at 1 Gpc (3.1e25 m)", 3.086e25)]:
        dtau = a_c * l * (tau / l) ** chi / {2: math.sqrt(2), 3: 1, 4: 1}[d] if False else None
    # clock noise in length units: sd(L) * l / (mean L per unit T), mean L/T ~ m_d
print("  (filled in below with the fitted constants)")
for d in (2, 4):
    chi, zeta, a_c, a_w = res[d]
    for name, tau in [("1 s of flight", 2.998e8), ("1 Gpc", 3.086e25)]:
        nt = tau / l
        sd_len = a_c * nt ** chi * l      # chain-length sd converted at ~1 element per l of proper time
        wander = a_w * nt ** zeta * l
        print(f"  d={d} {name:14s}: clock/length noise ~ {sd_len:.2e} m   chain wander ~ {wander:.2e} m   (alpha = 1-chi = {1-chi:.3f})")
