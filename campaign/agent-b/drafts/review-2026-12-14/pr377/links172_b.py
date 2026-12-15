"""Agent B independent build of LAW-0172's link-field horizon entropy (Sorkin-Johnston state on the massless link matrix).
Unit-density 3+1 Minkowski diamond of height D centred at the origin; horizon x = t; cut t = 0.
Molecule: base e with t_e < 0, x_e > t_e, whose only future element with t < 0 is f, with x_f < t_f.
Per molecule: nu = sqrt(V_ee V_ff - V_ef^2), entropy s(nu). Also checks 4V^2 = -D^2 diagonal = link degree and the bound."""
import math, sys
import numpy as np
rng = np.random.default_rng(1729)


def s_of(nu):
    nb = nu - 0.5
    return (nb + 1) * math.log(nb + 1) - (nb * math.log(nb) if nb > 0 else 0.0)


def diamond(D):
    vol = math.pi / 24 * D**4
    n = rng.poisson(vol)
    P = []
    while len(P) < n:
        m = 4 * n
        t = (rng.random(m) - 0.5) * D
        x = (rng.random((m, 3)) - 0.5) * D
        r = np.linalg.norm(x, axis=1)
        ok = r < D / 2 - abs(t)
        P.extend(np.column_stack([t[ok], x[ok]]).tolist())
    P = np.array(P[:n])
    return P[np.argsort(P[:, 0])]


def run(D, trials):
    rows = []
    for _ in range(trials):
        P = diamond(D)
        n = len(P)
        t = P[:, 0]; X = P[:, 1:]
        dt = t[:, None] - t[None, :]
        dx2 = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)
        C = (dt > 0) & (dt * dt > dx2)          # C[i,j]: j precedes i
        Cf = C.astype(np.float32)
        between = (Cf @ Cf) > 0.5
        L = C & ~between                        # links
        Dm = L.astype(float) - L.T.astype(float)
        w, U = np.linalg.eigh(-(Dm @ Dm))
        w = np.clip(w, 0, None)
        V = 0.5 * (U * np.sqrt(w)) @ U.T
        deg = L.sum(0) + L.sum(1)
        assert np.allclose(4 * np.diag(V @ V), deg, atol=1e-6)
        assert (np.diag(V) <= math.sqrt(max(n - 1, 1)) / 2 + 1e-9).all()
        ents = []
        pre = t < 0
        for e in np.nonzero(pre & (X[:, 0] > t))[0]:
            fut = np.nonzero(C[:, e] & pre)[0]
            if len(fut) == 1:
                f = fut[0]
                if X[f, 0] < t[f]:
                    nu = math.sqrt(max(V[e, e] * V[f, f] - V[e, f] ** 2, 0.25))
                    ents.append((s_of(nu), math.log(1 + 1 / (nu - 0.5)) if nu > 0.5 else float('inf')))
        rows.append((n, ents))
    mols = sum(len(r[1]) for r in rows)
    allS = [e[0] for r in rows for e in r[1]]
    allz = [e[1] for r in rows for e in r[1]]
    empty = sum(1 for r in rows if not r[1])
    meanN = np.mean([r[0] for r in rows])
    print(f"  D={D:2d} trials={trials} mean N={meanN:7.1f} molecules={mols:4d} empty={empty:2d} "
          f"mean entropy={np.mean(allS) if allS else float('nan'):.4f} lowest gap={min(allz) if allz else float('nan'):.4f} "
          f"bound 1+ln(sqrt(N-1)/2)={1+math.log(math.sqrt(meanN-1)/2):.3f}")
    return D, np.mean(allS) if allS else float('nan')


print("== Link-field horizon modes (A's table: D=4 .6744, 6 1.1137, 8 1.4339 mean separate entropy) ==")
res = [run(4, 24), run(6, 24), run(8, 24), run(10, 12), run(12, 6)]
Ds = np.array([r[0] for r in res]); Ss = np.array([r[1] for r in res])
a, b = np.polyfit(np.log(Ds), Ss, 1)
print(f"  fit mean entropy per molecule = {b:.3f} + {a:.3f} ln D")
Dh = 311192.0
ext = b + a * math.log(Dh)
print(f"  extrapolated to the Hubble-diameter benchmark D = {Dh:.0f}: {ext:.2f} nats per molecule per scalar (bound 24.934)")
print(f"  scalar-equivalents needed for 36.276: {36.276/ext:.2f} (extrapolated mean), {36.276/24.934:.3f} (bound)")
print("\n== Bound arithmetic ==")
EN = math.pi / 24 * Dh**4
print(f"  Poisson mean of the benchmark diamond = {EN:.4e} (A: 1.228e21)")
print(f"  relaxed bound at 2 EN: {1+math.log((1+math.sqrt(2*EN))/2):.4f} (A: 24.934)")
c = 20 * math.pi / math.sqrt(3)
print(f"  events needed for c = {c:.5f}: 1 + 4 exp(2(c-1)) = {1+4*math.exp(2*(c-1)):.3e} (A: 1.74e31)")
print(f"  equivalent diamond diameter: {(4*math.exp(2*(c-1))/(math.pi/24))**0.25/Dh:.1f} x the benchmark")
