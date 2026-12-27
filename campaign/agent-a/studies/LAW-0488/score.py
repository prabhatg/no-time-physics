"""Score the frozen LAW-0488 formulas on published numbers. Standard library only."""
import csv
from fractions import Fraction as F
from math import sqrt, log, comb, erf

d = {}
with open('data.csv', newline='') as f:
    for row in csv.DictReader(f):
        d[row['key']] = (float(row['value']), float(row['sigma']) if row['sigma'] else None)

print('Mark fraction mu: every odd closure leaves an orthogonal mark with probability mu.')
print('Ordinary quantum mechanics without a supplied register has mu = 0. The compulsory version has mu = 1.')
for key, label in (('ion_bell_infidelity', 'ion gate, Bell-state infidelity (primary, more conservative)'),
                   ('ion_gate_error', 'ion gate, isolated gate error')):
    x, s = d[key]
    best = 2 * x
    lim = 2 * (x + 1.645 * s)
    z = (0.5 - x) / s
    print(f'{label}: 1 - F = {x:.4f} +- {s:.4f}')
    print(f'  mu central {best:.4f}, one-sided 95% upper limit {lim:.4f}')
    print(f'  mu = 1 predicts F <= 0.5: {z:.0f} reported standard errors away, log10 likelihood ratio to mu = 0 about {-z * z / (2 * log(10)):.0f}')
t1 = d['giant_t1_us'][0] * 1e-6
gmax = 4 * d['giant_gamma0_mhz'][0] * 1e6
r_t1 = (1 / (2 * 3.141592653589793 * t1)) / gmax
r_nr = d['giant_gamma_nr_mhz'][0] * 1e6 / gmax
print('giant atom, extended mapping (propagation phase, not a commutator), no uncertainties published:')
print(f'  residual over largest rate from T1: {r_t1:.3e}, mu <= {2 * r_t1 / (1 + r_t1):.3e}')
print(f'  residual over largest rate from the quoted gamma_nr: {r_nr:.3e}, mu <= {2 * r_nr / (1 + r_nr):.3e}')
print('  the two published numbers disagree by a factor of six; the looser one is carried; descriptive only')
m = d['law0487_chip_overlap_floor'][0]
p = d['law0487_photon_success'][0]
print(f'carried from LAW-0487, not rescored: plaquette chip mu < {1 - m:.4f}; photonic order interferometer mu <= {1 - (2 * p - 1):.3f}')
print('neutron spinor rotation: source gives a period, no contrast at 0 and at one full turn; not scored')
print('forbidden lines: no mapping from order parity to spatial parity without a supplied double-well register; not scored')

print()
print('Prospective matched-word test, odd pair ABAB, BABA against even pair ABBA, BAAB, every launch counted')
print('Frozen design: two-sided pooled two-proportion test at size .05, 50000 launches per arm (normal approximation)')
NL, ZC = 50000, 1.959963984540054


def phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def zpower(b, mueta):
    p1, p2 = b + (1 - b) * mueta, b
    pbar = (p1 + p2) / 2
    se0 = sqrt(2 * pbar * (1 - pbar) / NL)
    se1 = sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / NL)
    return phi(((p1 - p2) - ZC * se0) / se1) + phi((-(p1 - p2) - ZC * se0) / se1)


for b in (0.001, 0.01, 0.05):
    lo, hi = 0.0, 0.5
    for _ in range(60):
        mid = (lo + hi) / 2
        if zpower(b, mid) < 0.9:
            lo = mid
        else:
            hi = mid
    print(f'  background {b}: size {zpower(b, 0.0):.4f}, 90% power at mark fraction times efficiency {hi:.5f}, power at 0.01 {zpower(b, 0.01):.4f}')
print('Later refinement, labelled: exact test on randomized pairs of launches in which exactly one arm emits')
N, T = 1024, 544
size = F(sum(comb(N, k) for k in range(T, N + 1)), 2 ** N)
print(f'  collect {N} such pairs; reject equal rates at {T} or more with the odd arm emitting; size {float(size):.6f} one-sided')


def power(q):
    return sum(comb(N, k) * q ** k * (1 - q) ** (N - k) for k in range(T, N + 1))


lo, hi = 0.5, 0.7
for _ in range(60):
    mid = (lo + hi) / 2
    if power(mid) < 0.9:
        lo = mid
    else:
        hi = mid
q90 = hi
odds = q90 / (1 - q90)
print(f'  90% power needs the odd arm to be the emitting one in {q90:.5f} of those pairs, an odds ratio of {odds:.4f}')
for b in (0.001, 0.01, 0.05):
    po = odds * b / (1 - b + odds * b)
    mueta = (po - b) / (1 - b)
    pairs = N / (po * (1 - b) + b * (1 - po))
    print(f'  background {b}: detects mark fraction times efficiency {mueta:.5f}, about {pairs:.0f} pairs')
print('positive control with the one-qubit record read in its own basis: odd words emit with probability eta, even words with the transient leak')

print()
print('Clock deficit of a moving ion against special relativity')
eps, seps = d['ives_stilwell_epsilon']
beta = d['ives_stilwell_beta'][0]
y = sqrt(1 - beta * beta)
coef = y / (2 * (1 - y))
kappa_dev, kappa_err = -coef * eps, coef * seps
print(f'beta {beta}: 1/gamma = {y:.6f}, clock deficit 1 - 1/gamma = {1 - y:.6f}, coefficient {coef:.4f}')
print(f'kappa - 1 = {kappa_dev:.2e} +- {kappa_err:.2e}')
print(f'Galilean kinematics, kappa = 0: {1 / kappa_err:.1e} reported standard errors away')
print('emergent and fundamental accounts both use kappa = 1: likelihood ratio one')
