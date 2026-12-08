"""Exact integer bounds for continuous matched readings on the T12 receiver."""
import argparse
import csv
from fractions import Fraction as F
from math import factorial, lcm
from pathlib import Path

CHAIN_LENGTH = 32
GATE = 16
ORDER = 48
SCALE = 2**112
TARGET = F(1, 5)
HERE = Path(__file__).resolve().parent


def integer_network(upper, lower, hopping):
    """Time-independent H/J as a weighted undirected graph with denominator den."""
    words = upper + lower
    first_chain = 2 + len(words)
    n = 3 * (first_chain + CHAIN_LENGTH)
    neighbours = [[] for _ in range(n)]
    den = lcm(3, hopping.denominator)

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
            hop(a, b, -hopping if arm_index == 0 and i == 0 else F(-1))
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


def propagate(upper, lower, hopping):
    neighbours, den, first = integer_network(upper, lower, hopping)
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
    return (mass, signed(1), signed(2)), error


def measurements(raw, state_error):
    # Projection on the receiver and each supported quadrature have norm one.
    tolerance = (2+state_error)*state_error
    mass = raw[0]
    lo, hi = mass-tolerance, mass+tolerance
    assert lo > 0
    def conditional(numerator):
        ratios = [(numerator+sign*tolerance)/m for sign in (-1,1) for m in (lo,hi)]
        return min(ratios), max(ratios)
    return (lo, hi), conditional(raw[1]), conditional(raw[2])


def outward(number, direction, digits=18):
    """Floor for direction −1; ceil for +1."""
    ten = 10**digits
    k = -direction * ((-direction * number.numerator * ten)//number.denominator)
    whole, frac = divmod(abs(k), ten)
    return f"{'-' if k<0 else ''}{whole}.{frac:0{digits}d}"


def certify(row):
    upper, lower = row["upper"], row["lower"]
    left, right = F(row["fine_lo"]), F(row["fine_hi"])
    assert left < right
    raw_left, error_left = propagate(upper, lower, left)
    raw_right, error_right = propagate(upper, lower, right)
    _, a_left, _ = measurements(raw_left, error_left)
    _, a_right, _ = measurements(raw_right, error_right)
    # Any point of this bracket differs from the exact left-endpoint state
    # by at most t*|v−left| because the perturbation has norm |v−left|.
    mass, _, b = measurements(raw_left, error_left + GATE*(right-left))
    assert a_left[1] < TARGET < a_right[0] or a_right[1] < TARGET < a_left[0]
    assert mass[0] > F(1,20)
    display = [row["route"], upper, lower, str(left), str(right)]
    for interval in (a_left, a_right, mass, b):
        display.extend((outward(interval[0], -1), outward(interval[1], 1)))
    endpoint_error = max(error_left, error_right)
    display.append(f"1/{endpoint_error.denominator // endpoint_error.numerator}")
    return display


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--routes", type=Path, default=HERE.parent/"locked.csv")
    parser.add_argument("--out", type=Path, default=HERE/"bounds.csv")
    args = parser.parse_args()
    with args.routes.open() as stream:
        rows = list(csv.DictReader(stream))
    results = [certify(row) for row in rows]
    assert len(results) == 2
    by_b = sorted(results, key=lambda r: F(r[11]))
    gap = F(by_b[1][11])-F(by_b[0][12])
    with args.out.open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("route upper lower v_left v_right A_left_lo A_left_hi A_right_lo A_right_hi mass_lo mass_hi B_lo B_hi endpoint_state_error_upper".split())
        writer.writerows(results)
    gap = max(F(0), gap)
    print("Certified continuous crossings. Lower bound on conditional B separation:", outward(gap, -1, 12))
    print("Lower bound on maximum error of any common B prediction:", outward(gap/2, -1, 12))
    print("B separation above the frozen 0.02 threshold:", gap > F(1, 50))


if __name__ == "__main__":
    main()
