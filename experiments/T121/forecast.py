"""Public forecasts. Uses the measured calibration CSV and prescribed fixture settings."""
from math import pi, sqrt, log, cos, sin
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from common import PAR, EXP, METHODS, channels, read_csv, write_csv


def field(x, sheets):
    return sum(4 * a * np.minimum(x, s) * (1-np.maximum(x, s)) for s, a in sheets)


def qint(fun, sheets):
    return quad(fun, 0, 1, points=[s for s, _ in sheets], epsabs=2e-13)[0]


def ratio(rule, channel, sheets, k):
    def coeff(x):
        h = k * field(x, sheets)
        n = np.exp(-h)
        b = np.exp(h) if rule == "metric" else np.ones_like(n)
        index = np.exp(h) if rule == "photon_medium" else np.ones_like(n)
        return n, b, index

    if EXP == "T121":
        # Rayleigh-Ritz variational projection on flat clamped sine modes.
        # Split quadrature at all sheets, which are kinks of the potential.
        nodes, weights = np.polynomial.legendre.leggauss(64)
        edges = sorted([0, 1]+[s for s, _ in sheets])
        x = np.concatenate([(a+b+(b-a)*nodes)/2 for a,b in zip(edges, edges[1:])])
        w = np.concatenate([(b-a)*weights/2 for a,b in zip(edges, edges[1:])])
        n, b, _ = coeff(x)
        modes = np.arange(1,33)*pi
        basis = np.sin(x[:,None]*modes)
        slope = modes*np.cos(x[:,None]*modes)
        mass = PAR["scalar_mass"]
        kg = slope.T @ ((w*n/b)[:,None]*slope) + basis.T @ ((w*n*b*mass**2)[:,None]*basis)
        norm = basis.T @ ((w*b/n)[:,None]*basis)
        freq = np.sqrt(eigh(kg, norm, subset_by_index=(0,1), eigvals_only=True))
        return float((freq[1]-freq[0])/(sqrt((2*pi)**2+mass**2)-sqrt(pi**2+mass**2)))

    def kernel(x):
        n, b, refr = coeff(x)
        if EXP == "T120":
            return b/n
        if EXP == "G183":
            return b*refr/n
        if EXP == "G184":
            return b
        e = float(channel[1:])
        return b/n * sqrt(1-1/e**2) / sqrt(1-(n/e)**2)
    integral = qint(kernel, sheets)
    return 1/integral if EXP == "T120" else integral


def run():
    rec = read_csv("calibration.csv")[0]
    measured = int(rec["interior_cycles"])/int(rec["reference_cycles"])
    k = -log(measured)/float(rec["field_at_sample"])
    rows = []
    for name, sheets in PAR["cases"].items():
        for channel in channels():
            for rule in METHODS:
                r = ratio(rule, channel, sheets, k)
                phase = 2*pi*PAR["phase_cycles"]*(r-1) if EXP.startswith("T") else 0
                rows.append(dict(case=name, channel=channel, rule=rule, k_fit=k, ratio=r,
                                 real=cos(phase), imag=sin(phase)))
    write_csv("predictions.csv", list(rows[0]), rows)


if __name__ == "__main__":
    run()
