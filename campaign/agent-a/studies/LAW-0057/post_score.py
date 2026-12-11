"""Exercise Agent B's reference-drift challenge; outside the frozen score."""
import cmath
import json
import math

from apparatus import evolve

q = 0.5
x = math.sqrt(q)
words = {
    "loop": ((x, 1j*x, -x, -1j*x), 2*q),
    "twin_first": ((x, 1j*x, -1j*x, -x), 0),
    "twin_second": ((x, -x, 1j*x, -1j*x), 0),
}
weights = (0.0, 0.4, -0.1, 0.2)


def odd_phase(word, add_area_mimic):
    quadratures = []
    for pulses in (word, tuple(z.conjugate() for z in word)):
        occupancies, intrinsic = evolve(pulses, 0.25, True)
        assert occupancies[-1] < 1e-12
        drift = sum(w*z.imag/x for w,z in zip(weights, pulses))
        if add_area_mimic:
            # A history-dependent readout kick proportional to the same directed area.
            prefixes = [sum(pulses[:n]) for n in range(len(pulses))]
            drift += 0.3 * sum((z*p.conjugate()).imag for z,p in zip(pulses, prefixes)) / (2*q)
        quadratures.append(cmath.phase(intrinsic * cmath.exp(1j*drift)))
    return (quadratures[0] - quadratures[1]) / 2


slot_only = [odd_phase(word, False) for word, _ in words.values()]
with_mimic = [odd_phase(word, True) for word, _ in words.values()]
combined = slot_only[0] - slot_only[1] - slot_only[2]
combined_with_mimic = with_mimic[0] - with_mimic[1] - with_mimic[2]
assert abs(combined - words["loop"][1]) < 1e-12
assert abs(combined_with_mimic - words["loop"][1] - 0.3) < 1e-12
half_width = {n: 2.576 * math.sqrt(3) / (0.959 * math.sqrt(2*n)) for n in (1000, 2000, 10000)}
print(json.dumps({"slot_odd_phase_rad": slot_only, "with_area_mimic_rad": with_mimic,
                  "corrected_slot_rad": combined, "corrected_with_mimic_rad": combined_with_mimic,
                  "99_percent_half_width_rad_independent_shots": half_width}, sort_keys=True))
