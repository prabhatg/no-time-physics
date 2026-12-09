"""Enumerate alternate trap schedules using only the public design constants."""
from itertools import combinations
import math

from scipy.integrate import quad
from scipy.special import j0

g = 9.80665
period = math.sqrt(8 * 0.06 / g)
omega = 2 * math.pi / period
gamma = 1.83247e8
gradient = 0.76077e-6


def design_response(long_flights):
    # First and last flights remain at the nominal period.
    durations = [period] + [
        period * (1.12 if j in long_flights else 0.88) for j in range(2, 8)
    ] + [period]
    start = 0.
    integral = 0j
    for duration in durations:
        def height(t):
            return 0.5 * g * t * (duration - t)
        real = quad(lambda t: height(t) * math.cos(omega * (start + t)), 0, duration)[0]
        imag = quad(lambda t: height(t) * math.sin(omega * (start + t)), 0, duration)[0]
        integral += complex(real, imag)
        start += duration
    return sum(durations[:4]), float(j0(abs(gamma * gradient * integral)))


if __name__ == "__main__":
    for indices in combinations(range(2, 8), 3):
        fourth, x = design_response(indices)
        print(" ".join(map(str, indices)), f"{fourth:.6f} {x:+.6f}")
