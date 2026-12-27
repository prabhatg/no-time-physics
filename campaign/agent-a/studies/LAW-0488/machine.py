"""LAW-0488 exact checks. Standard library only. Integers, rationals and Q(sqrt 2)."""
from fractions import Fraction as F
from itertools import product
from math import comb

A, B = 'A', 'B'


def words(n):
    return (''.join(w) for w in product(A + B, repeat=n))


# A word is written as in L487.op: the leftmost letter is the leftmost factor,
# so it acts last. Chronological order is the reversed string.
def tally(w):
    na, nb = w.count(A), w.count(B)
    inv = sum(w[i + 1:].count(A) for i, x in enumerate(w) if x == B)
    co = sum(w[i + 1:].count(B) for i, x in enumerate(w) if x == A)
    return na, nb, inv, co


def step(s, e):
    x, y, m = s
    return (x ^ 1, y, m ^ y) if e == A else (x, y ^ 1, m)


def controller(w):
    s = (0, 0, 0)
    for e in reversed(w):
        s = step(s, e)
    return s


print('1. Controller, counts and order parity')
LMAX = 14
seen = accepted = idle = 0
for n in range(LMAX + 1):
    for w in words(n):
        na, nb, inv, co = tally(w)
        s = controller(w)
        assert s == (na % 2, nb % 2, co % 2)
        assert inv + co == na * nb
        closed = na % 2 == 0 and nb % 2 == 0
        assert (s == (0, 0, 1)) == (closed and inv % 2 == 1)
        assert (s == (0, 0, 0)) == (closed and inv % 2 == 0)
        seen += 1
        accepted += s == (0, 0, 1)
        idle += s == (0, 0, 0)
print(f'words through length {LMAX}: {seen}, closed odd {accepted}, closed even {idle}, failures 0')

print('2. Odd fraction among words with fixed even counts')
brute = {}
for n in range(0, 17, 2):
    for w in words(n):
        na, nb, inv, _ = tally(w)
        if na % 2 == 0 and nb % 2 == 0:
            e, o = brute.get((na, nb), (0, 0))
            brute[(na, nb)] = (e + (inv % 2 == 0), o + (inv % 2 == 1))
for (na, nb), (e, o) in brute.items():
    m, k = na // 2, nb // 2
    assert e + o == comb(na + nb, na) and e - o == comb(m + k, m), (na, nb, e, o)
print(f'brute force, lengths 0 to 16: {len(brute)} count pairs agree')
# Prepending A keeps the inversion count. Prepending B adds the number of A's.
N = 60
E = [[0] * (N + 1) for _ in range(N + 1)]
O = [[0] * (N + 1) for _ in range(N + 1)]
E[0][0] = 1
for a in range(N + 1):
    for b in range(N + 1 - a):
        if a == b == 0:
            continue
        e = o = 0
        if a:
            e, o = e + E[a - 1][b], o + O[a - 1][b]
        if b:
            if a % 2 == 0:
                e, o = e + E[a][b - 1], o + O[a][b - 1]
            else:
                e, o = e + O[a][b - 1], o + E[a][b - 1]
        E[a][b], O[a][b] = e, o
pairs = 0
for a in range(0, N + 1, 2):
    for b in range(0, N + 1 - a, 2):
        assert E[a][b] - O[a][b] == comb((a + b) // 2, a // 2)
        assert E[a][b] + O[a][b] == comb(a + b, a)
        pairs += 1
print(f'recurrence, lengths 0 to {N}: {pairs} count pairs agree')
for a, b in [(2, 2), (2, 4), (4, 4), (6, 6), (10, 10), (20, 20)]:
    p = F(O[a][b], E[a][b] + O[a][b])
    print(f'counts {a},{b}: odd fraction {p} = {float(p):.9f}, advantage over a coin {float(F(1, 2) - p):.3e}')

print('3. The LAW-0487 device')
# Basis (a, b, c). A flips the carrier when a is on. B signs it when b and c are on.
def act(w):
    out = []
    for a, b, c in product(range(2), repeat=3):
        sign = 1
        for e in reversed(w):
            if e == A:
                c ^= a
            elif b and c:
                sign = -sign
        out.append(((a, b, c), sign))
    return out


basis = list(product(range(2), repeat=3))
good = 0
for n in range(LMAX + 1):
    for w in words(n):
        s = controller(w)
        if s[:2] != (0, 0):
            continue
        want = [((a, b, c), -1 if s[2] and a and b else 1) for a, b, c in basis]
        assert act(w) == want
        good += 1
print(f'closed words through length {LMAX}: {good} act as 1 or S and restore the carrier')

print('4. Records with commuting updates')
ledgers = {
    'energy ledger 3 nA + 5 nB': (lambda r: r + 3, lambda r: r + 5, 0),
    'two cyclic counters': (lambda r: ((r[0] + 1) % 7, r[1]), lambda r: (r[0], (r[1] + 2) % 5), (0, 0)),
    'lossy multipliers mod 12': (lambda r: 2 * r % 12, lambda r: 3 * r % 12, 5),
}
for name, (ta, tb, r0) in ledgers.items():
    table, n_words = {}, 0
    for n in range(11):
        for w in words(n):
            r = r0
            for e in reversed(w):
                r = ta(r) if e == A else tb(r)
            key = (w.count(A), w.count(B))
            assert table.setdefault(key, r) == r
            n_words += 1
    print(f'{name}: {n_words} words, record fixed by the two counts in {len(table)} classes')
ta, tb = (lambda r: 2 * r % 12), (lambda r: (r + 1) % 12)
ends = []
for w in ('ABAB', 'AABB'):
    r = 5
    for e in reversed(w):
        r = ta(r) if e == A else tb(r)
    ends.append(r)
assert ends[0] != ends[1]
print(f'contrast, noncommuting doubling and shift mod 12: ABAB gives {ends[0]}, AABB gives {ends[1]}')


class Q2:
    """p + q sqrt(2) with rational p, q."""
    __slots__ = ('p', 'q')

    def __init__(self, p=0, q=0):
        self.p, self.q = F(p), F(q)

    def __add__(self, o):
        return Q2(self.p + o.p, self.q + o.q)

    def __sub__(self, o):
        return Q2(self.p - o.p, self.q - o.q)

    def __mul__(self, o):
        return Q2(self.p * o.p + 2 * self.q * o.q, self.p * o.q + self.q * o.p)

    def __neg__(self):
        return Q2(-self.p, -self.q)

    def key(self):
        return (self.p, self.q)


HALF_ROOT = Q2(0, F(1, 2))


def reg_step(v, e):
    """One qubit. A is Z. B is the Hadamard reflection. The axes are 45 degrees apart."""
    u, d = v
    if e == A:
        return (u, -d)
    return ((u + d) * HALF_ROOT, (u - d) * HALF_ROOT)


def ray(v):
    """Remove the overall sign."""
    k = (v[0].key(), v[1].key())
    n = ((-v[0]).key(), (-v[1]).key())
    return max(k, n)


print('5. One-qubit record, every word')
# Complete search of the product of controller and register. No length cutoff.
start = ((0, 0, 0), (Q2(1), Q2(0)))
frontier, table = [start], {((0, 0, 0), ray(start[1])): start}
while frontier:
    nxt = []
    for s, v in frontier:
        for e in (A, B):
            t, u = step(s, e), reg_step(v, e)
            k = (t, ray(u))
            if k not in table:
                table[k] = (t, u)
                nxt.append((t, u))
    frontier = nxt
ZERO, ONE = ray((Q2(1), Q2(0))), ray((Q2(0), Q2(1)))
for (s, r) in table:
    if s == (0, 0, 0):
        assert r == ZERO
    if s == (0, 0, 1):
        assert r == ONE
rays = {r for _, r in table}
print(f'reachable controller and register pairs: {len(table)}, register rays: {len(rays)}')
print('idle always pairs with |0>, odd closure always pairs with |1>')
pop = {}
for w in ('AABB', 'ABBA', 'BBAA', 'BAAB', 'ABAB', 'BABA'):
    v, trace = (Q2(1), Q2(0)), []
    for e in w:
        v = reg_step(v, e)
        p = v[1] * v[1]
        assert p.q == 0
        trace.append(p.p)
    pop[w] = trace
    print(f'{w} in time order: excited population after each event {[str(x) for x in trace]}, exposure before the last event {sum(trace[:-1])}')
assert all(pop[w][-1] == 0 for w in ('AABB', 'ABBA', 'BBAA', 'BAAB'))
assert all(pop[w][-1] == 1 for w in ('ABAB', 'BABA'))
print(f'mean exposure of the four even words {sum(sum(pop[w][:-1]) for w in ("AABB", "ABBA", "BBAA", "BAAB")) / 4}')

print('6. Classical records, every word')
def classical(k):
    """Count (TA, TB, start) on k states that mark order parity at every closure."""
    maps = list(product(range(k), repeat=k))
    total = reversible = 0
    example = None
    for ta in maps:
        for tb in maps:
            for x0 in range(k):
                ok, mark = True, None
                seen_pairs = {((0, 0, 0), x0)}
                frontier = [((0, 0, 0), x0)]
                while frontier and ok:
                    nxt = []
                    for s, r in frontier:
                        for e, f in ((A, ta), (B, tb)):
                            t, u = step(s, e), f[r]
                            if t == (0, 0, 0) and u != x0:
                                ok = False
                            if t == (0, 0, 1):
                                if mark is None:
                                    mark = u
                                if u != mark or u == x0:
                                    ok = False
                            if (t, u) not in seen_pairs:
                                seen_pairs.add((t, u))
                                nxt.append((t, u))
                    frontier = nxt
                if ok:
                    total += 1
                    rev = len(set(ta)) == k and len(set(tb)) == k
                    reversible += rev
                    if rev and example is None:
                        example = (ta, tb, x0, mark)
    return total, reversible, example


for k in (2, 3, 4):
    total, reversible, example = classical(k)
    print(f'{k} states: {total} working triples, {reversible} of them reversible' + (f', first reversible example TA={example[0]} TB={example[1]} start {example[2]} mark {example[3]}' if example else ''))
    assert (total == 0) == (k < 4)

print('7. Emission ceiling for two branches')
grid = [F(i, 8) for i in range(9)]
effects = worst = 0
for e11 in grid:
    for e22 in grid:
        for i in range(-8, 9):
            e12 = F(i, 8)
            if e12 * e12 <= e11 * e22 and e12 * e12 <= (1 - e11) * (1 - e22):
                effects += 1
                assert 4 * e12 * e12 <= 1
                for p in grid:
                    # squared difference 16 p (1-p) e12^2 against the ceiling 4 p (1-p)
                    assert 16 * p * (1 - p) * e12 * e12 <= 4 * p * (1 - p)
                if 4 * e12 * e12 == 1:
                    worst += 1
                    assert e11 == e22 == F(1, 2)
print(f'effects on the grid: {effects}, saturating ones: {worst}, all with diagonal 1/2')
print(f'ceiling squared at p = 1/4: {4 * F(1, 4) * F(3, 4)}  (difference at most sqrt(3)/2)')

print('8. Where the sign is visible in the LAW-0487 device, ++ probes')
amp = {(a, b): F(1, 2) for a in range(2) for b in range(2)}
odd = {k: v * (-1 if k == (1, 1) else 1) for k, v in amp.items()}
def reduced_a(psi):
    return [[sum(psi[(i, b)] * psi[(j, b)] for b in range(2)) for j in range(2)] for i in range(2)]
ra, rb = reduced_a(amp), reduced_a(odd)
print(f'probe a alone, even: {[[str(x) for x in r] for r in ra]}, odd: {[[str(x) for x in r] for r in rb]}')
px_even = F(1, 2) - ra[0][1]
px_odd = F(1, 2) - rb[0][1]
print(f'probability of the minus outcome on probe a alone: even {px_even}, odd {px_odd}, difference {px_odd - px_even}')
overlap = sum(amp[k] * odd[k] for k in amp)
print(f'overlap of the two probe states {overlap}, so the two-probe ceiling squared is {1 - overlap * overlap}')
print('carrier and unmarked controller: identical by check 3')

print('9. Mistuned one-qubit record')
from math import sin, cos, pi
def flip_probability(alpha, w):
    # A reflects about angle 0, B about angle alpha, acting on a real unit vector.
    v = (1.0, 0.0)
    for e in w:
        t = 0.0 if e == A else alpha
        c, s = cos(2 * t), sin(2 * t)
        v = (c * v[0] + s * v[1], s * v[0] - c * v[1])
    return v[1] ** 2
for eps in (0.0, 0.01, 0.05):
    alpha = pi / 8 + eps
    rows = []
    for w in ('ABAB', 'AABB', 'ABABABAB', 'ABABABABABAB'):
        j = (sum(1 for i, x in enumerate(w) if x == B and i % 2 == 0) - sum(1 for i, x in enumerate(w) if x == B and i % 2 == 1)) // 2
        p = flip_probability(alpha, w)
        assert abs(p - sin(4 * alpha * j) ** 2) < 1e-12
        rows.append(f'{w}:{p:.6f}')
    print(f'axis angle pi/8 + {eps}: ' + ' '.join(rows))

print('10. Boost and translation, exact')
# Units with c = 1. Rational boosts from Pythagorean triples.
def boost(v, g, ev):
    t, x = ev
    return (g * (t - v * x), g * (x - v * t))
checked = 0
for num, den, gn, gd in [(3, 5, 5, 4), (5, 13, 13, 12), (8, 17, 17, 15), (20, 29, 29, 21)]:
    v, g = F(num, den), F(gn, gd)
    assert g * g * (1 - v * v) == 1
    for a in (F(1), F(7, 3), F(-2, 5)):
        for ev in [(F(0), F(0)), (F(2), F(-1, 3)), (F(-5, 7), F(11, 2))]:
            t, x = ev
            e1 = (t, x + a)
            e2 = boost(v, g, e1)
            e3 = (e2[0], e2[1] - a)
            e4 = boost(-v, g, e3)
            assert e4 == (t - g * a * v, x - (g - 1) * a)
            # Galilean limit: same loop with t' = t, x' = x - v t returns exactly.
            g1 = (t, x + a)
            g2 = (g1[0], g1[1] - v * g1[0])
            g3 = (g2[0], g2[1] - a)
            g4 = (g3[0], g3[1] + v * g3[0])
            assert g4 == (t, x)
            checked += 1
print(f'loops checked: {checked}. Relativity: time shift -gamma a v, space shift -(gamma - 1) a. Galilei: none.')
v, g = F(3, 5), F(5, 4)
print(f'example v = 3/5, a = 1: time shift {-g * v}, space shift {-(g - 1)}')
print('11. Matched words: where the controller dwells and which edges it crosses')
from math import exp
def visits(w):
    """w in time order. Dwell counts of the controller square and crossings of its four edges."""
    s, occ, edges = (0, 0), {}, {}
    for k, e in enumerate(w):
        key = (e, s[1]) if e == A else (e, s[0])
        edges[key] = edges.get(key, 0) + 1
        s = (s[0] ^ 1, s[1]) if e == A else (s[0], s[1] ^ 1)
        if k < len(w) - 1:
            occ[s] = occ.get(s, 0) + 1
    return occ, edges
SQUARE = [(1, 0), (1, 1), (0, 1), (0, 0)]
EDGES = [(A, 0), (A, 1), (B, 0), (B, 1)]
rows = {}
for w in ('ABAB', 'BABA', 'AABB', 'ABBA', 'BAAB', 'BBAA'):
    occ, edges = visits(w)
    rows[w] = ([occ.get(k, 0) for k in SQUARE], [edges.get(k, 0) for k in EDGES])
    print(f'{w}: dwell at 10, 11, 01, 00 = {rows[w][0]}; crossings of A at y=0, A at y=1, B at x=0, B at x=1 = {rows[w][1]}')
def mean(ws, i):
    return [F(sum(rows[w][i][k] for w in ws), len(ws)) for k in range(4)]
odd_set, even_set = ('ABAB', 'BABA'), ('ABBA', 'BAAB')
assert mean(odd_set, 0) == mean(even_set, 0) and mean(odd_set, 1) == mean(even_set, 1)
assert mean(odd_set, 0) != mean(('AABB',), 0)
print(f'odd pair ABAB, BABA and even pair ABBA, BAAB: equal mean dwell {[str(x) for x in mean(odd_set, 0)]} and equal mean crossings {[str(x) for x in mean(odd_set, 1)]}')
print('the frozen pair ABAB, AABB is matched on counts only: AABB dwells once at 10, once at 00 and once at 01')
# An emitter on one edge: its count has the order parity on every closed word.
checked = 0
for n in range(0, LMAX + 1, 2):
    for w in words(n):
        if w.count(A) % 2 or w.count(B) % 2:
            continue
        m = controller(w[::-1])[2]
        _, edges = visits(w)
        assert all(edges.get(k, 0) % 2 == m for k in EDGES)
        checked += 1
print(f'closed words through length {LMAX}: {checked}; the crossing count of each single edge has the order parity')
print('one-edge emitter, quanta per word: ' + ', '.join(f'{w} {rows[w][1][1]}' for w in rows))
# A loss whose rate depends on where the controller dwells: first order cancels between the two pairs.
for g in (0.001, 0.01, 0.1):
    rate = {(1, 0): 1 * g, (1, 1): 2 * g, (0, 1): 3 * g, (0, 0): 0.0}
    def p_emit(w):
        return 1 - exp(-sum(rate[k] * n for k, n in zip(SQUARE, rows[w][0])))
    gap = sum(p_emit(w) for w in odd_set) / 2 - sum(p_emit(w) for w in even_set) / 2
    frozen = p_emit('ABAB') - p_emit('AABB')
    print(f'state-dependent loss, unit rate times dwell {g}: odd pair minus even pair {gap:.3e} (second order, 2 g^2 = {2 * g * g:.1e}); frozen pair ABAB minus AABB {frozen:.3e} (first order)')
print('all checks passed')
