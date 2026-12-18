"""Exact check of the scalar contact witness. No optimizer or project imports required."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path

Y = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
records = Path(__file__).with_name("packing.txt").read_text().split()
assert len(records) == 128
assert len(set(w[:4] for w in records)) == 128
# At a private link one lift fills two powers of the squared radius,
# and the other lift two more. det(I+r^2 I_4) has top coefficient one.
laplace = prod(2*j*(2*j+2) for j in range(1, 5))
assert laplace == 4**4 * factorial(4) * factorial(5) == 737280
assert comb(4, 4) == 1
assert factorial(4)*2**4 == 384
assert 75*factorial(4)*2**4 == 2*120**2
print("repeated-edge Laplacian", laplace, "private doubled star 1/75")


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def old(p):
    return all(x % 2 == 0 for x in p) and sum(p) % 4 == 2


def label(p):
    assert old(p)
    # Representatives of parity classes modulo complementation, with temporal bit 1.
    return Y.index(tuple((x//2 + 1 - p[3]//2) % 2 for x in p[:3]))


def check(m):
    # All coordinates doubled. First check the native box, then periodic lifts.
    N = 4*m
    L = 2*N
    n = N**4//2

    def wrap(p):
        return tuple(x % L for x in p)

    def delta(p, q):
        return tuple((x-y+N) % L-N for x, y in zip(p, q))

    def half(p):
        assert p[3] not in (0, N)
        return int(p[3] > N)

    def reflect(p):
        return wrap(p[:3] + (-p[3],))

    centers = set()
    full = Counter()
    visible = [set(), set()]
    chosen = [set(), set()]
    states = [[], []]
    stars = 0
    for tile in product(range(m), repeat=4):
        shift = tuple(8*x for x in tile)
        for w in records:
            a = tuple(map(int, w[:4]))
            c = add(a, shift)
            assert c not in centers and not old(c)
            centers.add(c)
            suffix = tuple(map(int, w[4:]))
            if all(x % 2 for x in c):
                axes = [r for r in product((-1, 1), repeat=4)
                        if r[0] == 1 and old(add(c, r))]
            else:
                assert all(x % 2 == 0 for x in c)
                axes = [tuple(2*int(i == j) for i in range(4)) for j in range(4)]
            assert len(axes) == 4
            assert all(dot(r, r) == 4 for r in axes)
            assert all(dot(u, v) == 0 for u, v in combinations(axes, 2))
            if len(suffix) == 4:
                assert set(suffix) <= {0, 1}
                rays = [tuple((2*b-1)*x for x in r) for b, r in zip(suffix, axes)]
                tips = [wrap(add(c, r)) for r in rays]
                assert set(map(label, tips)) == set(range(4))
                full.update(tips)
                stars += 1
                continue
            assert len(suffix) == 3 and all(x % 2 for x in c)
            assert a[3] in (3, 5) and max(suffix) <= 3
            sign = -1 if a[3] == 3 else 1
            h = 1 if sign == -1 else 3
            local_tip = tuple(2*x for x in suffix+(h,))
            step = tuple((x-y+4) % 8-4 for x, y in zip(local_tip, a))
            p = wrap(add(c, step))
            side = half(c)
            rays = [tuple(sign*r[3]*x for x in r) for r in axes]
            tips = [wrap(add(c, r)) for r in rays]
            assert set(map(label, tips)) == set(range(4))
            assert all(half(q) == side and q[3] == p[3] for q in tips)
            assert p in tips and delta(p, c) in rays
            if m == 1:
                assert (sign if side == 0 else -sign) == -1
            states[side].append((c, tips))
            visible[side].update(tips)
            assert p not in chosen[side]
            chosen[side].add(p)
            full[p] += 4

    assert stars == 68*m**4
    assert len(full) == n and all(old(p) and deg == 4 for p, deg in full.items())
    assert not visible[0] & visible[1]
    counts = []
    for side in range(2):
        assert len(states[side]) == len(chosen[side]) == 30*m**4
        assert visible[side] == chosen[side]
        if m == 1:
            h = 2 if side == 0 else 6
            all_tips = {q+(h,) for q in product(range(0, 8, 2), repeat=3) if old(q+(h,))}
            assert all_tips - visible[side] == {
                tuple(2*x for x in y)+(h,) for y in Y[2*side:2*side+2]
            }
        assert all(label(p) == label(reflect(p)) for p in visible[side])
        # Four marks per center. Total capacity of all visible tips is attained.
        counts.append([4*sum(label(p) == j for p in visible[side]) for j in range(4)])
    A, B = counts
    assert A == [30*m**4-2*m**3]*2+[30*m**4+2*m**3]*2
    assert B == A[::-1]
    assert len(set(A)) > 1 and len(set(B)) > 1
    assert all(x+y+stars == n for x, y in zip(A, B))
    assert all(any(2*x+stars != n for x in vals) for vals in counts)
    print("N", N, "states", len(states[0]), len(states[1]), "stars", stars,
          "class marks", A, B, "cross filled, both diagonals excluded")


for period in (1, 3, 5):
    check(period)
