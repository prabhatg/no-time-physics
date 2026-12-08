"""Integer Taylor action for the T14 closed finite receiver at gate 16."""
from fractions import Fraction as F
from math import factorial, lcm

CHAIN_LENGTH = 32
GATE = 16
ORDER = 48
SCALE = 2**112


def integer_network(upper, lower, controls):
    """Time-independent H/J as a weighted undirected graph with denominator den."""
    words = upper + lower
    first_chain = 2 + len(words)
    n = 3 * (first_chain + CHAIN_LENGTH)
    neighbours = [[] for _ in range(n)]
    den = lcm(3, *(x.denominator for x in controls))

    def edge(a, b, strength):
        scaled = strength * den
        assert scaled.denominator == 1
        neighbours[a].append((b, scaled.numerator))
        neighbours[b].append((a, scaled.numerator))

    def hop(a, b, strength=F(-1)):
        for j in range(3):
            edge(3*a+j, 3*b+j, strength)

    first = 2
    for arm_index, arm in enumerate((upper, lower)):
        walk = [0, *range(first, first+len(arm)), 1]
        for i, (a, b) in enumerate(zip(walk, walk[1:])):
            strength = F(-1)
            if i == 0:
                strength = -controls[arm_index]
            elif arm_index == 0 and i == len(arm):
                strength = -controls[2]
            hop(a, b, strength)
        for i, label in enumerate(arm, first):
            if label == "A":
                edge(3*i, 3*i+1, F(2, 3))
            elif label == "B":
                edge(3*i, 3*i+2, F(1))
            elif label != ".":
                raise ValueError(f"Unknown contact {label}")
        first += len(arm)
    hop(1, first_chain)
    for pos in range(first_chain, first_chain+CHAIN_LENGTH-1):
        hop(pos, pos+1)
    return neighbours, den, 3*first_chain


def propagate(upper, lower, controls, include_b=False, include_ab=False):
    neighbours, den, first = integer_network(upper, lower, controls)
    n = len(neighbours)
    # Symmetry implies the spectral norm is bounded by the maximum absolute row sum.
    norm_bound = F(max(sum(abs(w) for _, w in row) for row in neighbours), den)
    tail = norm_bound**(ORDER+1) / factorial(ORDER+1)
    # A component is rounded to the nearest grid point once per unit step.
    rounding = F(n, SCALE)
    error = GATE * (2*tail + rounding)
    assert error < 1  # Together with induction guarantees each trial vector has norm <2.
    real, imag = [0]*n, [0]*n
    real[0] = SCALE
    for _ in range(GATE):
        tr, ti = real, imag
        sr, si = real, imag
        common = 1
        for j in range(1, ORDER+1):
            # tr+i*ti = (-i den H)^j times the initial integer vector.
            tr, ti = ([sum(w*ti[b] for b, w in row) for row in neighbours],
                      [-sum(w*tr[b] for b, w in row) for row in neighbours])
            factor = den*j
            sr = [factor*a+b for a, b in zip(sr, tr)]
            si = [factor*a+b for a, b in zip(si, ti)]
            common *= factor
        def round_nearest(v):
            return [(2*a+common)//(2*common) for a in v]
        real, imag = round_nearest(sr), round_nearest(si)
    mass = F(sum(x*x for x in real[first:]) + sum(x*x for x in imag[first:]), SCALE**2)
    def signed(probe):
        total = sum(imag[i+probe]*real[i] - real[i+probe]*imag[i]
                    for i in range(first, n, 3))
        return F(-2*total, SCALE**2)
    pop_a = F(sum(real[i+1]**2 + imag[i+1]**2 for i in range(first,n,3)), SCALE**2)
    spectator = F(sum(real[i+2]**2 + imag[i+2]**2 for i in range(first,n,3)), SCALE**2)
    values = (mass, signed(1), pop_a, spectator)
    if include_b:
        values += (signed(2),)
    if include_ab:
        assert include_b
        cross = sum(real[i+1]*real[i+2]+imag[i+1]*imag[i+2] for i in range(first,n,3))
        values += (F(2*cross,SCALE**2),)
    return values, error


