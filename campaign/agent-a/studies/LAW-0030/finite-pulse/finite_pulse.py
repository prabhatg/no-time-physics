"""Dimensionless finite-pulse cooling benchmark; opens no held trace."""
import json
import math


def integrate(f, low, high, n):
    h = (high - low) / n
    return h / 3 * (f(low) + f(high) + sum(
        (4 if i % 2 else 2) * f(low + i*h) for i in range(1, n)
    ))


def intervals(f, n):
    return [integrate(f, 1.5, 2.0, n), integrate(f, 1.2, 1.5, n)]


def summarize(values):
    return dict(upper_tau=values[0], lower_tau=values[1],
                upper_over_lower=values[0] / values[1])


bench = {}
for exponent in (4.0, 4.7, 5.0, 6.0):
    def integrand(theta):
        return exponent * theta / (theta**exponent - 1)
    fast, slow = intervals(integrand, 256), intervals(integrand, 1024)
    assert max(abs(a-b) for a,b in zip(fast, slow)) < 1e-9
    bench[str(exponent)] = summarize(slow)
print(json.dumps({
    "kind": "analytic pre-score benchmark",
    "energy_retention": summarize([
        math.log((hi*hi-1)/(lo*lo-1)) for lo,hi in ((1.5,2.0),(1.2,1.5))
    ]),
    "temperature_retention": summarize([
        math.log((hi-1)/(lo-1)) for lo,hi in ((1.5,2.0),(1.2,1.5))
    ]),
    "electron_phonon_energy_balance": bench,
}, indent=2))
