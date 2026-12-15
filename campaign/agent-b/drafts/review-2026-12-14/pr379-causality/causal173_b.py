"""Agent B independent test of LAW-0173's causality finding (shared registers vs independent interval ports).
Written without A's code. Three parts (A's Lean reduction already covers the triangular-unitary fact):
 A. The V counterexample: one base b, two incomparable tips t1, t2; relative-mode phase c = 4/sqrt6 on (b,t).
 B. Every naturally labelled order on n <= 5 events: does the result depend on which linear extension
    (update order) is used, and can an excitation reach an incomparable event? Shared modes vs ports.
 D. Field level on a 3+1 sprinkling: retarded kernel and Pauli-Jordan commutator vanish between
    spacelike events; the Sorkin-Johnston Wightman function does not (correlation without signal)."""
import itertools, math
import numpy as np

c = 4 / math.sqrt(6)
rng = np.random.default_rng(20261215)


def rel_gate(n, a, b, phase):
    """One-particle unitary: phase on the relative mode (a-b)/sqrt2, sum mode idle."""
    U = np.eye(n, dtype=complex)
    r = np.zeros(n); r[a] = 1 / math.sqrt(2); r[b] = -1 / math.sqrt(2)
    return U + (np.exp(1j * phase) - 1) * np.outer(r, r)


# ---- A. V counterexample
b, t1, t2 = 0, 1, 2
G1, G2 = rel_gate(3, b, t1, c), rel_gate(3, b, t2, c)
for name, U in [("t1 then t2", G2 @ G1), ("t2 then t1", G1 @ G2)]:
    print(f"A  shared base, {name}: P(t1->t2) = {abs(U[t2, t1])**2:.6f}, P(t2->t1) = {abs(U[t1, t2])**2:.6f}")
print(f"A  sin^4(c/2) = {math.sin(c/2)**4:.6f};  ||[G1,G2]|| = {np.linalg.norm(G1@G2-G2@G1, 2):.6f}")
# Signalling form: Alice at t1 chooses to inject an excitation or not; Bob at t2 counts.
U = G2 @ G1
print(f"A  Bob's click rate: Alice sends 1 -> {abs(U[t2, t1])**2:.6f}, Alice sends 0 -> 0.  One-shot signal between incomparable events.")
# Port version: ports p1 (b->t1) and p2 (b->t2); gate i acts on (port_i, t_i) only.
P1, P2 = rel_gate(5, 3, 1, c), rel_gate(5, 4, 2, c)   # modes: 0 b, 1 t1, 2 t2, 3 p1, 4 p2
print(f"A  ports: ||[G1,G2]|| = {np.linalg.norm(P1@P2-P2@P1, 2):.1e}, P(t1->t2) = {abs((P2@P1)[2,1])**2:.1e}")


# ---- B. All naturally labelled orders through 5 events
def orders(n):
    pairs = [(i, j) for j in range(n) for i in range(j)]
    for bits in itertools.product([0, 1], repeat=len(pairs)):
        R = np.zeros((n, n), bool)
        for (i, j), v in zip(pairs, bits):
            R[i, j] = v
        if all(R[i, k] for i in range(n) for j in range(n) for k in range(n) if R[i, j] and R[j, k]):
            yield R


def links(R):
    n = len(R)
    return [(i, j) for i in range(n) for j in range(n) if R[i, j] and not any(R[i, k] and R[k, j] for k in range(n))]


def extensions(R):
    n = len(R)
    return [p for p in itertools.permutations(range(n)) if all(p.index(i) < p.index(j) for i in range(n) for j in range(n) if R[i, j])]


def haar(k):
    z = (rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))) / math.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def evolve(R, order, model, local):
    """Shared: event j acts with a relative-mode gate on (m_i, m_j) for each past link i, then a local unitary on m_j.
    Ports:  each link (i,j) owns a port mode; at i the port is loaded from m_i by a relative gate; at j it is read
            into m_j by a relative gate. Event j touches only m_j and ports on its own links."""
    n = len(R); L = links(R)
    port = {l: n + k for k, l in enumerate(L)}
    N = n + (len(L) if model == "ports" else 0)
    U = np.eye(N, dtype=complex)
    for j in order:
        if model == "shared":
            for i in sorted(i for i, jj in L if jj == j):
                U = rel_gate(N, i, j, c) @ U
        else:
            for l in sorted(l for l in L if l[1] == j):
                U = rel_gate(N, port[l], j, c) @ U
            for l in sorted(l for l in L if l[0] == j):
                U = rel_gate(N, j, port[l], c) @ U
        G = np.eye(N, dtype=complex); G[j, j] = local[j]
        U = G @ U
    return U[:n, :n]


for n in range(2, 6):
    tot = 0; dep = {"shared": 0, "ports": 0}; leak = {"shared": 0, "ports": 0}; backc = {"shared": 0, "ports": 0}; maxleak = {"shared": 0.0, "ports": 0.0}
    for R in orders(n):
        tot += 1
        exts = extensions(R)
        local = np.exp(1j * rng.uniform(0, 2 * np.pi, n))
        for model in ("shared", "ports"):
            outs = [evolve(R, e, model, local) for e in exts]
            if max(np.abs(np.abs(o) ** 2 - np.abs(outs[0]) ** 2).max() for o in outs) > 1e-12:
                dep[model] += 1
            # transfer into events that are neither in the future of nor equal to the source
            worst = 0.0; back = 0.0
            for o in outs:
                for x in range(n):
                    for y in range(n):
                        if x != y and not R[y, x] and not R[x, y]:
                            worst = max(worst, abs(o[x, y]) ** 2)      # incomparable: a signal across space
                        if R[x, y]:
                            back = max(back, abs(o[x, y]) ** 2)        # from a later event into an earlier register
            if worst > 1e-12:
                leak[model] += 1
            if back > 1e-12:
                backc[model] += 1
            maxleak[model] = max(maxleak[model], worst)
    print(f"B  n={n}: {tot} naturally labelled orders | update-order dependent: shared {dep['shared']}, ports {dep['ports']} | "
          f"reach an incomparable event: shared {leak['shared']} (max P {maxleak['shared']:.4f}), ports {leak['ports']} (max P {maxleak['ports']:.1e}) | "
          f"later-to-earlier register: shared {backc['shared']}, ports {backc['ports']}")

# ---- D. Field level on a 3+1 diamond sprinkling
def diamond(D):
    vol = math.pi / 24 * D**4
    n = rng.poisson(vol); P = []
    while len(P) < n:
        m = 4 * n
        t = (rng.random(m) - .5) * D; x = (rng.random((m, 3)) - .5) * D
        ok = np.linalg.norm(x, axis=1) < D / 2 - abs(t)
        P.extend(np.column_stack([t[ok], x[ok]]).tolist())
    P = np.array(P[:n]); return P[np.argsort(P[:, 0])]

for D in (6, 8):
    P = diamond(D); n = len(P); t = P[:, 0]; X = P[:, 1:]
    dt = t[:, None] - t[None, :]; dx2 = ((X[:, None] - X[None]) ** 2).sum(-1)
    C = (dt > 0) & (dt * dt > dx2)                       # C[i,j]: j precedes i
    Cf = C.astype(float); L = C & ~((Cf @ Cf) > .5)
    Lf = L.astype(float); bcoef = -0.1   # any coefficient: K is a power series in L, so its support is the causal relation
    K = Lf @ np.linalg.inv(np.eye(n) - bcoef * Lf)       # retarded kernel: sum over link paths
    Delta = K - K.T                                      # Pauli-Jordan
    w, U = np.linalg.eigh(1j * Delta)
    W = (U[:, w > 1e-10] * w[w > 1e-10]) @ U[:, w > 1e-10].conj().T   # SJ Wightman (positive part)
    spacelike = ~C & ~C.T & ~np.eye(n, dtype=bool)
    print(f"D  D={D}: N={n}, spacelike pairs {spacelike.sum()//2} | max |K| {np.abs(K[spacelike]).max():.1e}, "
          f"max |Delta| {np.abs(Delta[spacelike]).max():.1e}, max |W| {np.abs(W[spacelike]).max():.3f}, "
          f"median |W| {np.median(np.abs(W[spacelike])):.3f} (median |W| on causal pairs {np.median(np.abs(W[C])):.3f})")
