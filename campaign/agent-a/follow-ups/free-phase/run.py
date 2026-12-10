"""Replay issue 77. The local evolution has no frequency or proper-time input."""
import csv
import gzip
import io
import json
import math
from pathlib import Path

import numpy as np


SITES = 4096
LAYERS = 240
ANGLES = (12, 6, 3)  # m = pi / denominator
VELOCITIES = (0.0, 0.2, 0.4, -0.4)
WIDTHS = (64, 32)
OUT = Path(__file__).resolve().parent


def prepare(den, speed, width):
    angle = math.pi / den
    momentum = math.asin(speed * math.tan(angle) / math.sqrt(1 - speed**2))
    c, s = math.cos(angle), math.sin(angle)
    coin = np.array([[c, -s], [s, c]])
    translation = np.diag(np.exp([-1j * momentum, 1j * momentum]))
    values, vectors = np.linalg.eig(translation @ coin)
    spinor = vectors[:, values.imag.argmin()]
    position = np.arange(SITES) - SITES // 2
    envelope = np.exp(-position**2 / (4 * width**2) + 1j * momentum * position)
    packet = spinor[:, None] * envelope / np.linalg.norm(envelope)
    # Two equal-weight orthogonal tags. Keep each tag normalized separately.
    return np.stack([packet, packet.conj()]), c, s


def advance(tags, c, s):
    right, left = tags[:, 0], tags[:, 1]
    return np.stack([np.roll(c * right - s * left, 1, axis=1),
                     np.roll(s * right + c * left, -1, axis=1)], axis=1)


def observe(den, speed, width, trace):
    tags, c, s = prepare(den, speed, width)
    beats = []
    max_norm_error = 0.0
    for layer in range(LAYERS + 1):
        location = round(speed * layer)
        plus, minus = tags[:, 0, SITES // 2 + location]
        beat = minus * plus.conjugate()
        beats.append(beat)
        trace.writerow([den, speed, width, layer, location, f"{beat.real:.12e}", f"{beat.imag:.12e}"])
        tag_norms = np.sum(abs(tags)**2, axis=(1, 2))
        max_norm_error = max(max_norm_error, float(max(abs(tag_norms - 1))))
        if layer < LAYERS:
            tags = advance(tags, c, s)
    phases = np.unwrap(np.angle(beats))
    return dict(advance=float(phases[-1] - phases[0]),
                max_step=float(max(abs(np.diff(phases)))),
                min_relative_fringe=float(min(abs(np.array(beats))) / abs(beats[0])),
                norm_error=max_norm_error)


def predicted_ratio(den, speed):
    angle = math.pi / den
    momentum = math.asin(speed * math.tan(angle) / math.sqrt(1 - speed**2))
    frequency = math.acos(math.cos(angle) * math.cos(momentum))
    return (frequency - speed * momentum) / angle


def main():
    out = io.StringIO(newline="")
    trace = csv.writer(out, lineterminator="\n")
    trace.writerow(["pi_over_m", "speed", "width", "layer", "site", "fringe_re", "fringe_im"])
    rows = []
    gaps = []
    for width in WIDTHS:
        rates = {}
        for den in ANGLES:
            for speed in VELOCITIES:
                data = observe(den, speed, width, trace)
                if speed == 0:
                    rest = data["advance"]
                ratio = data["advance"] / rest
                predicted = predicted_ratio(den, speed)
                good = (abs(ratio - predicted) < .002 and data["max_step"] < math.pi - .05
                        and data["min_relative_fringe"] >= .1 and data["norm_error"] < 1e-10)
                rates[den, speed] = ratio
                rows.append(dict(width=width, pi_over_m=den, speed=speed, ratio=ratio,
                                 predicted=predicted, passed=good, **data))
        for speed in (.2, .4, -.4):
            for den1, den2 in [(6, 3), (12, 6)]:
                gap = rates[den1, speed] - rates[den2, speed]
                expected = predicted_ratio(den1, speed) - predicted_ratio(den2, speed)
                gaps.append(dict(width=width, speed=speed, denominators=[den1, den2],
                                 gap=gap, predicted=expected, passed=abs(gap - expected) < .002))
        for row in rows:
            if row["width"] == width and row["speed"] == .4:
                parity_error = abs(row["ratio"] - rates[row["pi_over_m"], -.4])
                row.update(parity_error=parity_error, passed=row["passed"] and parity_error < .002)
    (OUT / "traces.csv.gz").write_bytes(gzip.compress(out.getvalue().encode(), mtime=0))
    report = dict(cases=rows, gaps=gaps, passed=all(r["passed"] for r in rows + gaps))
    (OUT / "result.json").write_text(json.dumps(report, indent=2) + "\n")
    if not report["passed"]:
        raise SystemExit("A frozen gate failed; retain the result.")


if __name__ == "__main__":
    main()
