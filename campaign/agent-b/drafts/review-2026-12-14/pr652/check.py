# Agent B checks for LAW-0307 (#652). Exact arithmetic (Fraction / Gaussian rationals) unless marked Monte Carlo.
import itertools, numpy as np
from fractions import Fraction as Fr
from math import comb
# ---- Gaussian rationals
class G:
    __slots__ = ('r','i')
    def __init__(s, r, i=Fr(0)): s.r, s.i = Fr(r), Fr(i)
    def __add__(s, o): return G(s.r+o.r, s.i+o.i)
    def __mul__(s, o): return G(s.r*o.r - s.i*o.i, s.r*o.i + s.i*o.r)
    def abs2(s): return s.r*s.r + s.i*s.i
p = G(Fr(1,2), Fr(1,2)); q = G(Fr(1,2), Fr(-1,2)); ONE = G(1)
def gpow(x, k):
    out = ONE
    for _ in range(k): out = out*x
    return out
def histories(N):
    hs = [((), frozenset(), ONE)]          # rel as frozenset of (a,b) meaning b < a
    for k in range(N):
        new = []
        for tag, rel, amp in hs:
            for bits in itertools.product([0,1], repeat=k):
                S = {i for i in range(k) if bits[i]}
                if any((i, j) in rel and j not in S for i in S for j in range(k)): continue   # must be a downset
                maxima = [i for i in S if not any((j, i) in rel for j in S)]
                r2 = rel | {(k, i) for i in S}
                new.append((tag+(k,), r2, amp * gpow(p, len(maxima)) * gpow(q, k-len(S))))
        hs = new
    return hs
def canon(rel, N):
    best = None
    for perm in itertools.permutations(range(N)):
        inv = {perm[i]: i for i in range(N)}
        key = tuple(sorted((inv[a], inv[b]) for a, b in rel))
        if best is None or key < best: best = key
    return best
def is_weak_order(rel, N):          # ordinal sum of antichains: incomparability is transitive (equivalence)
    comp = lambda a, b: (a, b) in rel or (b, a) in rel
    return all(not (not comp(a,b) and not comp(b,c) and a!=c and comp(a,c)) for a in range(N) for b in range(N) for c in range(N) if len({a,b,c})==3)
def two_spacelike_chains(rel, N):
    chains = [(a, b) for (b, a) in rel]       # a < b
    comp = lambda x, y: (x, y) in rel or (y, x) in rel
    for (a, b), (c, d) in itertools.combinations(chains, 2):
        if len({a,b,c,d}) == 4 and not any(comp(x, y) for x in (a, b) for y in (c, d)): return True
    return False
print("== 1. Growth census, complex percolation p=(1+i)/2, closing condition on final unlabelled orders")
for N in range(2, 7):
    hs = histories(N); cls = {}
    for tag, rel, a in hs:
        c = canon(rel, N); cls[c] = cls.get(c, G(0)) + a
    norm = sum((v.abs2() for v in cls.values()), Fr(0))
    weak = sum(1 for c in cls if is_weak_order(set(c), N))
    labs = sum(1 for c in cls if two_spacelike_chains(set(c), N))
    labs_weak = sum(1 for c in cls if is_weak_order(set(c), N) and two_spacelike_chains(set(c), N))
    print(f" N={N}: histories {len(hs)}, unlabelled orders {len(cls)}, norm sum|a(C)|^2 = {norm} ({float(norm):.4f}); "
          f"weak (layered) orders {weak}; with two spacelike 2-chains {labs}, of which layered {labs_weak}")
print("== 2. Flat 4D diamond triple statistic: exact fractions and Monte Carlo (seed 2026)")
P = [Fr(53,70), Fr(33,175), Fr(9,175), Fr(1,350)]
print(" sum =", sum(P), " mean comparable pairs =", sum(k*P[k] for k in range(4)), "(= 3 x 1/10)")
rng = np.random.default_rng(2026)
def sample(n):
    out = np.empty((0, 4))
    while len(out) < n:
        t = rng.random(4*n); x = rng.uniform(-.5, .5, (4*n, 3)); r = np.linalg.norm(x, axis=1)
        ok = r < np.minimum(t, 1-t); out = np.vstack([out, np.column_stack([t[ok], x[ok]])])
    return out[:n]
n = 1_000_000; A, B, C = sample(n), sample(n), sample(n)
def comp(U, W):
    dt = U[:,0]-W[:,0]; dx = np.linalg.norm(U[:,1:]-W[:,1:], axis=1); return np.abs(dt) > dx
k = comp(A,B).astype(int) + comp(B,C) + comp(A,C)
for j in range(4):
    f = np.mean(k == j); print(f"  P({j} comparable) MC {f:.5f} +- {np.sqrt(f*(1-f)/n):.5f}   exact {float(P[j]):.5f}")
print("== 3. Binomial operating point: reject layering at >= 12 positives in 131 triples")
def tail_ge(n, k, pr): return sum(Fr(comb(n, j))*pr**j*(1-pr)**(n-j) for j in range(k, n+1))
fa = tail_ge(131, 12, Fr(3,100)); miss = 1 - tail_ge(131, 12, Fr(33,175) - Fr(3,100))
print(f" false alarm (p=.03): {float(fa):.8f}   miss (p=33/175-.03): {float(miss):.8f}")
print("== 4. Bell score at eta=.85, V=1: 2 eta^2 sqrt2 + 2(1-eta)^2 =", 2*.85**2*np.sqrt(2) + 2*.15**2)
