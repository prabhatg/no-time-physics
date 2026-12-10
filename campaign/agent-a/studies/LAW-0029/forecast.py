"""Replay the prospective axial clock forecast with Python 3."""
import json
import math

ANCHOR_HZ = 14_350_000
SETTINGS = {"A": 0.34, "B": 0.60, "C": 0.80}
A = 0.0011


def root_factor(a, q, order):
    # Solve the homogeneous n>=1 rows backwards with unit DC displacement.
    ratios = [0.0] * (order + 2)
    for n in range(order, 0, -1):
        ratios[n] = q / (a - 4 * n*n - q * ratios[n+1])
    amplitudes = [math.prod(ratios[1:n+1]) for n in range(1, order+1)]
    kinetic = sum(n**2 * c**2 for n, c in enumerate(amplitudes, 1))
    stark = sum(n**4 * c**2 for n, c in enumerate(amplitudes, 1))
    return math.sqrt(kinetic / stark)


def contrast(order, q, q_ref=SETTINGS["A"], a=A, a_ref=A):
    return ANCHOR_HZ * (root_factor(a, q, order) /
                        root_factor(a_ref, q_ref, order) - 1)


def main():
    rows = {}
    for name, q in SETTINGS.items():
        full = contrast(12, q)
        two = contrast(2, q)
        assert abs(full - contrast(8, q)) < 1e-6
        # Linearized design budget. Refreeze using measured covariance.
        steps = (1e-4, 1e-4, 2e-4, 2e-4)
        point = (q, SETTINGS["A"], A, A)
        sensitivities = []
        for index, step in enumerate(steps):
            plus, minus = list(point), list(point)
            plus[index] += step
            minus[index] -= step
            sensitivities.append(round((contrast(12, *plus) -
                                        contrast(12, *minus))/2, 3))
        rows[name] = {
            "q": q, "full_hz": round(full, 3), "two_hz": round(two, 3),
            "separation_hz": round(abs(full-two), 3),
            "signed_one_sigma_calibration_terms_hz": sensitivities,
        }
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
