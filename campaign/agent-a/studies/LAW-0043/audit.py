"""Independent six-spin audit. Run with Python 3.10+ and assertions enabled.

All matrices are sparse dictionaries keyed by computational basis indices.
Only integers and fractions enter. A common square root on a Kraus operator
is squared in the recorded probability. Nothing is read from the apparatus.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb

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


def norm2(a):
    return sum((v * v for v in a.values()), F(0))


def rank(a):
    """Column count of pivots under exact forward elimination."""
    pivots = {}
    for (i, j), v in sorted(a.items()):
        pivots.setdefault(i, {})[j] = v
    rows = list(pivots.values())
    bases = {}
    for row in rows:
        while row:
            j = min(row)
            if j not in bases:
                bases[j] = row
                break
            u = bases[j]
            scale = row[j] / u[j]
            for k, v in u.items():
                row[k] = row.get(k, 0) - scale * v
                if not row[k]:
                    del row[k]
    return len(bases)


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


def exploratory(flags, b, high):
    """Seventh spin (the missing original) stays outside the reader.

    For R the projector on the symmetric block of three plus the missing
    original, rho = R/40. Each branch contributes ||R K R||_F^2 / 40.
    The unscored answer retains a possible radical from silent cross terms.
    """
    r = symmetric(A + (6,), 2*N)
    assert tr(r) == 40

    def compression(op):
        extended = {(i + e, j + e): v for (i, j), v in op.items() for e in (0, N)}
        return multiply(r, multiply(extended, r))

    constant = sum(norm2(compression(f)) for f in flags) / 80
    q, h = compression(b), compression(high)
    constant += (norm2(q) + F(3, 5) * norm2(h)) / 40
    radical = sum(v * h.get(ij, 0) for ij, v in q.items()) / 20
    print(f'Exploratory recovery with substitute under damage = {constant} + ({radical}) sqrt(3/5).')


def audit():
    triple = symmetric(A)
    states = [symmetric(A + (k,)) for k in labels]
    assert tr(triple) == 32 and all(tr(p) == 20 for p in states)
    # Sigma_i . Sigma_j = 2 SWAP_ij - I for six spin halves.
    casimir = combine((-3, eye), *((1, swap(i, j)) for i, j in combinations(range(6), 2)))
    sectors = [sector(j, casimir, triple) for j in range(4)]
    assert [tr(p) for p in sectors] == [1, 9, 15, 7]
    assert combine(*((1, p) for p in sectors)) == triple
    for j, p in enumerate(sectors):
        components = [multiply(p, s) for s in states]
        for t in components:
            assert t == adj(t) == multiply(t, t)
            assert tr(t) == [0, 3, 10, 7][j]
        if j in (2, 3):
            # A zero-error flag must annihilate both wrong supports.
            # The sum of either pair has no kernel on the indicated sector.
            assert all(rank(combine((1, v), (1, w))) == tr(p)
                       for v, w in combinations(components, 2))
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
    for k, state in enumerate(states):
        probs = []
        recovered = F(0)
        for f in flags:
            part = multiply(f, state)
            probs.append(norm2(part) / 40)
            recovered += norm2(multiply(state, part)) / 40
        assert probs == [F(3, 40) * (u == k) for u in range(3)]
        for c, p in [(1, b), (F(3, 5), high)]:
            part = multiply(p, state)
            # Cross terms vanish as state commutes with the sector projector.
            assert multiply(one, state) == multiply(state, one)
            recovered += c * norm2(multiply(state, part)) / 20
        assert isinstance(recovered, F) and recovered == F(79, 80)
    # With the fourth original inaccessible and a mixed replacement,
    # the accessible state is identity on the 32-dimensional triple sector.
    false = [norm2(multiply(f, triple)) / 64 for f in flags]
    assert false == [F(9, 160)] * 3
    print('Exact six-spin audit passed. Every pair spans J=2 and J=3.')
    print('Ideal calls 3/40, errors 0, sector recovery 79/80 in each model.')
    print('Fresh substitute under damage gives 9/160 for each of the three labels.')
    exploratory(flags, b, high)


if __name__ == '__main__':
    audit()
