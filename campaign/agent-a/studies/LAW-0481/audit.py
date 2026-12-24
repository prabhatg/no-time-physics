"""Deterministic finite witnesses. No experimental data or model code."""
from itertools import permutations
from fractions import Fraction as F
from math import factorial
from collections import Counter


def shape(g):
    unseen = set(g)
    lengths = []
    while unseen:
        j = unseen.pop()
        i = g[j]
        k = 1
        while i != j:
            unseen.remove(i)
            i = g[i]
            k += 1
        lengths.append(k)
    return tuple(sorted(lengths))


n = 5
G = list(permutations(range(n)))
classes = Counter(map(shape, G))
m = 2 * (len(classes)-1) + 1
print("n, classes, odd order sufficient, rank required, budget D=2",
      n, len(classes), m, factorial(n), 2**n)
assert 2**n < factorial(n) and m == 13

# One arbitrary admissible set of real overlaps: unequal binary tags.
# One-copy trace moments satisfy h_k=h_{k-1} - q(1-q)h_{k-2}.
h = [F(2), F(1)]
for _ in range(2, n+1):
    h.append(h[-1] - F(9, 50) * h[-2])


def pairval(k):
    v = F((-1)**(n-len(k)))
    for j in k:
        v *= h[j]
    return v


overlaps = {pairval(k) for k in classes}
squares = {x*x for x in overlaps if abs(x) < 1}
assert len(squares) == len(classes)-1
for x in overlaps:
    f = x ** (m-2*len(squares))
    for s in squares:
        f *= (x*x-s)/(1-s)
    assert f == int(x == 1)
print("normalized homogeneous separator on all class overlaps: exact")
p = F(16, 25)
assert h[2] == p and h[3] == F(23, 50)
for r in [1, 3]:
    print("root count, transposition, triple binary, triple diffuse, triple shared parity",
          r, -p**r, h[3]**r, F(4, 5)**(3*r), 1)
    print("two disjoint swaps, factored vs shared", p**(2*r), 1)
    assert h[3]**r < F(4, 5)**(3*r) < 1
