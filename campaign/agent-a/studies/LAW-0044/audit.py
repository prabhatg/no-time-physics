"""Independent eight-spin traces using only Python integer and rational arithmetic.

Build the reader by permutation polynomials adapted from LAW-0043's exact
audit. Use an ensemble of 20 orthogonal unnormalized vectors on eight
spins, carrying forward each outcome before testing recovery. A probability
is represented by (a,b) for a + b sqrt(3/5). Float conversion occurs only
in the final comparison to a separate numerical apparatus.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm, sqrt
import csv

N = 64
A = (0, 1, 2)
labels = (3, 4, 5)  # intact, slipped, damaged
eye = {(i, i): F(1) for i in range(N)}


def combine(*terms):
    r = {}
    for c, a in terms:
        for ij, v in a.items():
            r[ij] = r.get(ij, 0) + c * v
    return {ij: v for ij, v in r.items() if v}


def multiply(a, b):
    r, rows = {}, {}
    for (i, j), v in b.items():
        rows.setdefault(i, []).append((j, v))
    for (i, k), u in a.items():
        for j, v in rows.get(k, ()):
            r[i, j] = r.get((i, j), 0) + u * v
    return {ij: v for ij, v in r.items() if v}


def tr(a):
    return sum(v for (i, j), v in a.items() if i == j)


def adj(a):
    return {(j, i): v for (i, j), v in a.items()}


def symmetric(sites, nstates=N):
    """A uniform average over every output with the same weight on sites."""
    mask = sum(1 << s for s in sites)
    r = {}
    for x in range(nstates):
        n = (x & mask).bit_count()
        for subset in combinations(sites, n):
            y = (x & ~mask) | sum(1 << s for s in subset)
            r[y, x] = F(1, comb(len(sites), n))
    return r


def swap(i, j):
    a = {}
    for x in range(N):
        bit = ((x >> i) ^ (x >> j)) & 1
        a[x ^ (bit << i) ^ (bit << j), x] = F(1)
    return a


def sector(j, c, parent):
    """Spectral projector on the parent space via polynomial interpolation."""
    p = parent
    for k in range(4):
        if j != k:
            d = F(1, j * (j + 1) - k * (k + 1))
            p = multiply(p, combine((d, c), (-k * (k + 1) * d, eye)))
    assert p == adj(p) == multiply(p, p)
    return p


def six_spin_maps():
    triple = symmetric(A)
    states = [symmetric(A + (k,)) for k in labels]
    assert tr(triple) == 32 and all(tr(p) == 20 for p in states)
    # Sigma_i . Sigma_j = 2 SWAP_ij - I for six spin halves.
    casimir = combine((-3, eye), *((1, swap(i, j)) for i, j in combinations(range(6), 2)))
    sectors = [sector(j, casimir, triple) for j in range(4)]
    assert [tr(p) for p in sectors] == [1, 9, 15, 7]
    assert combine(*((1, p) for p in sectors)) == triple
    one = sectors[1]
    parts = [multiply(one, s) for s in states]
    g = combine(*((1, t) for t in parts))
    low = combine((F(5, 3), one), (F(-4, 3), g))
    high = combine((1, one), (-1, low))
    for p, lam, r in [(low, F(1, 2), 3), (high, F(5, 4), 6)]:
        assert p == adj(p) == multiply(p, p)
        assert multiply(g, p) == combine((lam, p))
        assert tr(p) == r
    inverse = combine((2, low), (F(4, 5), high))
    assert multiply(g, inverse) == one
    # Omit sqrt(1/2) on labels. The silent map is B + sqrt(3/5) H.
    flags = [multiply(t, inverse) for t in parts]
    b = combine((1, eye), (-1, one))
    assert not multiply(b, high)
    completeness = combine((1, b), (F(3, 5), high),
                           *((F(1, 2), multiply(adj(f), f)) for f in flags))
    assert completeness == eye
    return [*flags, b, high]


# Computational order from the low bit: A3, S4, B4, socket, other, R.
# Convert the six-spin maps to exact integer column operations.
def operators():
    maps = six_spin_maps()
    scale = lcm(*(v.denominator for m in maps for v in m.values()))
    out = []
    for m in maps:
        cols = defaultdict(list)
        for (i,j),v in m.items():
            cols[j].append((i, int(v*scale)))
        out.append(cols)
    return scale, out


def act(cols, vec):
    out = defaultdict(int)
    for j,x in vec.items():
        for i,y in cols[j % 64]:
            out[i + (j & ~63)] += x*y
    return {i:z for i,z in out.items() if z}


def witness(vec, sign):
    # Twice either the singlet (sign -1) or triplet (sign +1) projector.
    out = defaultdict(int)
    for j,x in vec.items():
        swapbit = ((j >> 5) ^ (j >> 7)) & 1
        out[j] += x
        out[j ^ (160*swapbit)] += sign*x
    return {i:z for i,z in out.items() if z}


def sources(k, partner):
    # A3 + k are symmetric, R and partner form a singlet. The two
    # remaining slots are unpolarized. Each column has weight 1/20.
    block = A+(k,)
    u,v = sorted(set(range(8))-set(block)-{partner,7})
    for n in range(5):
        for x in [0,1<<u,1<<v,(1<<u)+(1<<v)]:
            vec = {}
            for sites in combinations(block,n):
                y = x + sum(1<<s for s in sites)
                vec[y+(1<<partner)] = 1
                vec[y+128] = -1
            assert len(vec)==2*comb(4,n)
            yield vec, len(vec)*20


def pair_products(vec, radical, k):
    # Squared norm and squared projected norm of vec+sqrt(3/5)*radical.
    # The recovery projector acts on A3+k. Within a fixed-weight fiber
    # of those four bits, it replaces all entries by the fiber mean.
    mask = 7 + (1 << k)
    grouped = defaultdict(lambda: [0, 0])
    p0 = p1 = r0 = r1 = 0
    for i in vec.keys() | radical.keys():
        x, y = vec.get(i, 0), radical.get(i, 0)
        p0 += 5*x*x + 3*y*y
        p1 += 2*x*y
        fiber = grouped[(i & ~mask, (i & mask).bit_count())]
        fiber[0] += x
        fiber[1] += y
    # 12 is divisible by all five binomial coefficients for four sites.
    for (_, n), (x, y) in grouped.items():
        factor = 12 // comb(4, n)
        r0 += factor*(5*x*x + 3*y*y)
        r1 += factor*2*x*y
    return F(p0, 5), F(p1), F(r0, 60), F(r1, 12)


def compute(truth, link, policy, scale, ops):
    # Locate the fourth original and the other half of the singlet.
    k = {'I':3, 'S':4, 'D':6 if link=='spare' else 5}[truth]
    partner = 3 if truth=='D' else 6 if link=='spare' else 5
    flags = (0,) if policy=='none' else (-1, 1)
    rows = defaultdict(lambda:[F(0)]*4)
    for source, weight_den in sources(k, partner):
        for w in flags:
            start = witness(source, w) if policy in ('W', 'before') else source
            if policy == 'W':
                labels, maps, base = '-', [start], 1
            else:
                labels, base = 'ISD?', scale**2
                maps = [act(op, start) for op in ops]
                if policy == 'after':
                    maps = [witness(v, w) for v in maps]
            for i,label in enumerate(labels):
                # Three conclusive maps have an omitted factor 1/sqrt(2).
                den = weight_den*base*(4 if w else 1)*(2 if label in 'ISD' else 1)
                result = pair_products(maps[i], maps[4] if label=='?' else {}, k)
                flag = {-1:'1', 1:'0', 0:'-'}[w]
                row = rows[flag, label]
                for j,value in enumerate(result):
                    row[j] += value/den
    assert sum(r[0] for r in rows.values()) == 1
    assert sum(r[1] for r in rows.values()) == 0
    return rows


def exact_rows():
    scale, ops = operators()
    for truth in 'ISD':
        for link in ['real','spare']:
            for policy in ['W','none','before','after']:
                for (w, label), pair in compute(truth, link, policy, scale, ops).items():
                    yield (truth, link, policy, w, label), pair


def audit():
    # Write the exact independent traces before consulting the evaluator.
    rows = dict(exact_rows())
    keys = ['truth','link','policy','w','label']
    with open('exact.csv', 'w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(keys + ['mass_a','mass_b','recovery_a','recovery_b'])
        for key, pair in rows.items():
            out.writerow([*key, *pair])
    assert len(rows) == 132
    with open('branches.csv') as f:
        for rec in csv.DictReader(f):
            key = tuple(rec[k] for k in keys)
            a,b,c,d = rows.pop(key)
            p, r = a+b*sqrt(3/5), c+d*sqrt(3/5)
            assert -1e-10 <= r <= p+1e-10
            assert abs(float(rec['mass'])-p) < 1e-10, (key,p,rec)
            assert abs(float(rec['recovery'])-r) < 1e-10, (key,r,rec)
    assert not rows
    print('Exact permutation audit passed all 132 branch masses and joint recoveries.')


if __name__ == '__main__':
    audit()
