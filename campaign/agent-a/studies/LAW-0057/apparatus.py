"""Synthetic Ramsey apparatus, independent of the forecast equations."""
import cmath
import math


def pulse_word(strength, orientation, mode):
    x = math.sqrt(strength)
    y = orientation * 1j * x
    if mode == "retrace":
        return x, y, -y, -x
    return x, y, -x, -y / (2 if mode == "open" else 1)


def evolve(pulses, diagonal_gain, conditional):
    amplitude = 0j
    phase_factor = 1 + 0j
    occupation = [0.0]
    for index, pulse in enumerate(pulses):
        if conditional:
            # The two Ramsey arms see different displacement histories.
            phase_factor *= cmath.exp(1j * (pulse * amplitude.conjugate()).imag)
        amplitude += pulse
        occupation.append(abs(amplitude) ** 2)
        if index < 3:
            phase_factor *= cmath.exp(1j * diagonal_gain * occupation[-1])
    if conditional:
        # Final branch overlap against the undisplaced vacuum.
        phase_factor *= math.exp(-occupation[-1] / 2)
    return occupation, phase_factor


def issue(strengths, sign, mode="square"):
    a, b, spectator = strengths
    a_record, a_ramsey = evolve(pulse_word(a, sign, mode), 0.25, True)
    b_record, b_ramsey = evolve(
        pulse_word(b, 1, "retrace" if mode == "retrace" else "square"),
        0.375, False,
    )
    s_record, _ = evolve(
        pulse_word(spectator, 1, "retrace" if mode == "retrace" else "square"),
        0, False,
    )
    return (a_record, b_record, s_record), (a_ramsey, b_ramsey)
