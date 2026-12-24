"""Independent finite-mode audit, exact integer arithmetic throughout."""
from itertools import permutations
from collections import defaultdict
from math import comb


def extract(k, modes):
    # Character of total sector k+1 times Weyl denominator.
    rho = tuple(reversed(range(modes)))
    terms = defaultdict(int)
    for p in permutations(rho):
        sign = (-1)**sum(u < v for i, u in enumerate(p) for v in p[i+1:])
        for a in range(k+1):
            for b in range(k+2-a) if modes == 3 else [k+1-a]:
                r = (a, b) if modes == 2 else (a, b, k+1-a-b)
                if max(r) <= k:
                    degrees = tuple(x+y for x, y in zip(p, r))
                    if all(x > y for x, y in zip(degrees, degrees[1:])):
                        terms[tuple(x-y for x, y in zip(degrees, rho))] += sign
    return {i: v for i, v in terms.items() if v}


for k in range(1, 65):
    assert extract(k, 2) == {(k, 1): 1}
    expected = {(k, 1, 0): 1}
    if k > 1:
        expected[(k-1, 1, 1)] = -1
    assert extract(k, 3) == expected
    target = comb(k+3, 2)-3
    assert target == k*(k+2) - k*(k-1)//2
    if k in [1, 2, 3, 8, 64]:
        print("K", k, "proposed sector dimension", target, "U(3) multiplicities", expected)
print("K from 1 through 64 verified for 2 and 3 modes")
