"""Independent exact witnesses for LAW-0483. Python standard library."""
from itertools import permutations, product
from fractions import Fraction as F
from math import prod

I = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))


def transpose(A):
    return tuple(zip(*A))


def mul(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in transpose(B)) for r in A)


def order(A):
    B = I
    for i in range(1, 25):
        B = mul(B, A)
        if B == I:
            return i
    raise ValueError(A)


def signed_permutations():
    for p in permutations(range(3)):
        sign = (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        for s in product((-1, 1), repeat=3):
            if sign*prod(s) == 1:
                yield tuple(tuple(s[i]*x for x in I[p[i]]) for i in range(3))


group = set(signed_permutations())
assert len(group) == 24 and {mul(a, b) for a in group for b in group} == group
assert all(mul(transpose(a), a) == I for a in group)
print("Cubic returns", len(group), "orders", sorted({order(a) for a in group}))

# Average every elementary matrix under conjugation. Only scalar matrices
# are fixed. In particular there is no invariant proper orthogonal projector.
for i, j in product(range(3), repeat=2):
    E = tuple(tuple(int((a, b) == (i, j)) for b in range(3)) for a in range(3))
    terms = [mul(mul(t, E), transpose(t)) for t in group]
    for a, b in product(range(3), repeat=2):
        assert sum(m[a][b] for m in terms) == 8*int(i == j and a == b)
print("Average of every Eij equals trace(Eij) I / 3")

# The only nodes of both examples have all sin k_i = 0.
charges = [prod(cosines) for cosines in product((-1, 1), repeat=3)]
assert sum(charges) == 0
print("Node Jacobian signs", charges, "total", sum(charges))

# Real scalar frequency along one axis: sin(k) + a sin(k)^3.
# Evaluate via its independent finite-range Fourier representation.
s, c = F(3, 5), F(4, 5)
for a in (1, 2):
    fundamental, third = 1 + F(3*a, 4), -F(a, 4)
    assert fundamental + 3*third == 1
    freq = fundamental*s + third*(3*s - 4*s**3)
    speed = fundamental*c + 3*third*(4*c**3 - 3*c)
    assert freq == s*(1 + a*s*s) and speed == c*(1 + 3*a*s*s)
    print("a", a, "zero slope 1, finite frequency", freq, "group speed", speed)
