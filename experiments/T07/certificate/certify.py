"""Certify T07 crossings over continuous route settings, using integer residuals."""
import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky, solve_continuous_lyapunov


@dataclass
class Gaussian:
    """Integer real and imaginary numerators. Denominators are tracked by the caller."""
    re: np.ndarray
    im: np.ndarray

    def adj(self):
        return Gaussian(self.re.T, -self.im.T)

    def __add__(self, other):
        return Gaussian(self.re + other.re, self.im + other.im)

    def __matmul__(self, other):
        return Gaussian(self.re @ other.re - self.im @ other.im,
                        self.re @ other.im + self.im @ other.re)

    def entry_sum(self):
        return int((abs(self.re) + abs(self.im)).sum())

    def max_row(self):
        return int((abs(self.re) + abs(self.im)).sum(axis=1).max())

    def numeric(self, denom):
        return (self.re.astype(float) + 1j * self.im.astype(float)) / float(denom)


def quantize(z, scale):
    def integer(a):
        return np.array([[round(float(x) * scale) for x in row] for row in a], dtype=object)
    return Gaussian(integer(z.real), integer(z.imag))


def zeros(n):
    return Gaussian(np.zeros((n, n), dtype=object), np.zeros((n, n), dtype=object))


def generator(upper, lower, hopping):
    labels = ['.', '.'] + list(upper + lower)
    k = zeros(3 * len(labels))
    d = 6 * hopping.denominator
    def hop(x, y, weight):
        w = weight * d
        assert w.denominator == 1
        k.im[x, y] = k.im[y, x] = w.numerator
    start = 2
    for idx, arm in enumerate((upper, lower)):
        previous = 0
        for j in range(len(arm) + 1):
            site = start + j if j < len(arm) else 1
            for internal in range(3):
                hop(3 * previous + internal, 3 * site + internal,
                    hopping if idx == 0 and j == 0 else F(1))
            previous = site
        start += len(arm)
    for site, label in enumerate(labels):
        if label in 'AB':
            hop(3 * site, 3 * site + (1 if label == 'A' else 2),
                F(-2, 3) if label == 'A' else F(-1))
    for pos in range(3, 6):
        k.re[pos, pos] = -(d // 2)
    return k, d


def decay_certificate(k, kd, radius):
    # P = L L* + I/scale^2 is strictly positive by construction.
    g = k.numeric(kd)
    n = len(g)
    trial = solve_continuous_lyapunov(g.conj().T, -np.eye(n))
    L = quantize(cholesky((trial + trial.conj().T) / 2, lower=True), 2**45)
    p, pd = L @ L.adj(), 2**90
    diag = np.diag_indices(n)
    p.re[diag] += 1
    defect = k.adj() @ p + p @ k
    defect.re[diag] += kd * pd
    p_norm = F(p.max_row(), pd)
    gamma = 1 - F(defect.max_row(), kd * pd) - 2 * radius * p_norm
    if gamma <= 0:
        raise ValueError('Uniform dissipativity certificate failed')
    return p_norm / gamma


def launch_estimate(k, kd):
    g = k.numeric(kd)
    launch = np.zeros_like(g)
    launch[0, 0] = 1
    xd = 2**100
    approx = solve_continuous_lyapunov(g, -launch)
    x = quantize((approx + approx.conj().T) / 2, xd)
    for j in range(3):
        defect = k @ x + x @ k.adj()
        defect.re[0, 0] += kd * xd
        if j < 2:
            delta = solve_continuous_lyapunov(g, -defect.numeric(kd * xd))
            x = x + quantize((delta + delta.conj().T) / 2, xd)
    return x, xd, F(defect.entry_sum(), kd * xd)


def port(q, xd, probe):
    return F(-2 * q.im[3 + probe, 3], xd)


def outward(value, direction):
    scale = 10**12
    numerator = direction * ((direction * value.numerator * scale) // value.denominator)
    sign = '-' if numerator < 0 else ''
    whole, digits = divmod(abs(numerator), scale)
    return f'{sign}{whole}.{digits:012d}'


def enclosure(lo, hi):
    return [outward(lo, 1), outward(hi, -1)]


def certify(upper, lower, center):
    # A certificate may be sought at several radii. Every verified inequality is exact.
    for exponent in (7, 8, 9, 10, 11, 12, 6):
        radius = F(1, 10**exponent)
        k, kd = generator(upper, lower, center)
        c = decay_certificate(k, kd, radius)
        x, xd, defect = launch_estimate(k, kd)
        b = port(x, xd, 2)
        b_error = c * (defect + 2 * radius * F(x.entry_sum(), xd))
        end = []
        for v in (center - radius, center + radius):
            edge, ed = generator(upper, lower, v)
            y, yd, yd_error = launch_estimate(edge, ed)
            a = port(y, yd, 1)
            end.append((a - c * yd_error, a + c * yd_error))
        target = F(1, 5)
        opposite = (end[0][1] < target < end[1][0] or end[1][1] < target < end[0][0])
        if opposite and b_error < F(1, 1000):
            return [str(center), str(radius), *enclosure(*end[0]), *enclosure(*end[1]),
                    *enclosure(b - b_error, b + b_error), outward(c, -1)]
    raise ValueError('No certified enclosure at the attempted radii')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--routes', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    with args.routes.open() as src:
        rows = list(csv.DictReader(src))
    out = []
    for row in rows:
        center = F(row['v']).limit_denominator(10**10)
        out.append([row['route'], row['upper'], row['lower'],
                    *certify(row['upper'], row['lower'], center)])
    assert len(out) == 2
    ordered = sorted(out, key=lambda r: F(r[-3]))
    assert F(ordered[1][-3]) - F(ordered[0][-2]) > F(1, 50)
    with args.out.open('w') as dest:
        writer = csv.writer(dest, lineterminator='\n')
        writer.writerow('route upper lower center radius A_left_lo A_left_hi A_right_lo A_right_hi B_lo B_hi inverse_bound'.split())
        writer.writerows(out)


if __name__ == '__main__':
    main()
