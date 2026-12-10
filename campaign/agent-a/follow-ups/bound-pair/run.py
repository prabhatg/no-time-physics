"""Local two-particle simulation and separate rest-only analytic forecast for #80."""
import csv
import gzip
import io
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

ROOT = Path(__file__).resolve().parent
MODES = {
    3: (0, .251378778, .511684267, -.511684267),
    6: (0, .366879817, .782150121, -.782150121),
}
SPEEDS = (0, .2, .4, -.4)
TIMES = np.arange(41)


def forecast(q0, k):
    u = 4 * q0 / math.sqrt(1 - q0**2)
    q = u / math.sqrt(u**2 + 16 * math.cos(k / 2)**2)
    return q / q0, u * q, math.sqrt((1 - q**2) / (2 * q**2))


def eigensystem(site, k, u, shift=0.0):
    diagonal = np.full(len(site), shift, dtype=float) - u * (site == 0)
    bonds = np.full(len(site) - 1, -2 * np.cos(k / 2))
    return eigh_tridiagonal(diagonal, bonds, lapack_driver="stev")


def energy(state, k, u):
    kinetic = -4 * math.cos(k / 2) * np.dot(state[:-1], state[1:])
    return kinetic - u * state[len(state) // 2]**2


def evolve(site, k, u, shift, initial):
    eigenvalues, modes = eigensystem(site, k, u, shift)
    coefficients = modes.T @ initial
    phases = np.exp(-1j * eigenvalues[:, None] * TIMES)
    return modes @ (coefficients[:, None] * phases)


def measure_clock(site, k, u, delta, initial, q0, uniform):
    perturb = delta / 2
    if uniform:
        weak = evolve(site, k, u, perturb * q0, initial)
        strong = evolve(site, k, u, -perturb * q0, initial)
    else:
        weak = evolve(site, k, u - perturb, 0, initial)
        strong = evolve(site, k, u + perturb, 0, initial)
    fringe = np.sum(weak.conj() * strong, axis=0)
    phase = np.unwrap(np.angle(fringe))
    rate = (phase[-1] - phase[0]) / (TIMES[-1] - TIMES[0])
    return fringe, rate, np.max(abs(np.diff(phase)))


def save_table(name, records):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerows(records)
    (ROOT / name).write_bytes(gzip.compress(stream.getvalue().encode(), mtime=0))


def main():
    rows, contrasts = [], []
    traces = [["L", "u", "k", "delta", "uniform", "t", "fringe_re", "fringe_im"]]
    images = [["L", "u", "k", "relative_site", "probability"]]
    for radius in (40, 64):
        site = np.arange(-radius, radius + 1)
        for u, modes in MODES.items():
            rest_rates = {}
            for speed, k in zip(SPEEDS, modes):
                eigenvalues, vectors = eigensystem(site, k, u)
                initial = vectors[:, 0]
                probability = initial**2
                q = probability[radius]
                if speed == 0:
                    q0 = q
                ideal_ratio, ideal_work, ideal_rms = forecast(q0, k)
                work = energy(initial, k, 0) - eigenvalues[0]
                null_work = energy(initial, k, u) - eigenvalues[0]
                current = 2 * math.sin(k / 2) * np.dot(initial[:-1], initial[1:])
                rms = np.sqrt(probability @ site**2)
                images.extend([radius, u, k, int(x), f"{p:.15e}"] for x, p in zip(site, probability))
                for delta in (.02, .01):
                    rates, moduli, steps = [], [], []
                    for uniform in (False, True):
                        fringe, rate, max_step = measure_clock(site, k, u, delta, initial, q0, uniform)
                        if speed == 0:
                            rest_rates[delta, uniform] = rate
                        rates.append(rate / rest_rates[delta, uniform])
                        moduli.append(float(min(abs(fringe))))
                        steps.append(float(max_step))
                        traces.extend([radius, u, k, delta, int(uniform), int(t),
                                       f"{z.real:.15e}", f"{z.imag:.15e}"] for t, z in zip(TIMES, fringe))
                    ratio, rival = rates
                    passed = all([abs(ratio - ideal_ratio) < .0002, abs(work - ideal_work) < .00001,
                                  abs(rms - ideal_rms) < .00001, abs(current - speed) < .00001,
                                  min(moduli) > .995, max(steps) < .1, abs(null_work) < 1e-10,
                                  abs(rival - 1) < 1e-8])
                    rows.append(dict(L=radius, u=u, delta=delta, speed=speed, k=k, q0=q0, q=q,
                                     current=current, rms=rms, predicted_rms=ideal_rms, work=work,
                                     predicted_work=ideal_work, no_quench=null_work, ratio=ratio,
                                     predicted_ratio=ideal_ratio, rival_ratio=rival,
                                     min_fringe=min(moduli), max_step=max(steps), passed=bool(passed)))
        for delta in (.02, .01):
            rates = {(r["u"], r["speed"]): r["ratio"] for r in rows if r["L"] == radius and r["delta"] == delta}
            gap = rates[6, .4] - rates[3, .4]
            parity = max(abs(rates[u, .4] - rates[u, -.4]) for u in MODES)
            contrasts.append(dict(L=radius, delta=delta, gap=gap, parity=parity,
                                  passed=bool(gap > 0 and abs(gap - .001988) < .0002 and parity < .0002)))
    save_table("fringes.csv.gz", traces)
    save_table("separations.csv.gz", images)
    passed = all(row["passed"] for row in rows + contrasts)
    (ROOT / "result.json").write_text(json.dumps(dict(passed=passed, arms=rows, contrasts=contrasts),
                                                 indent=2, allow_nan=False) + "\n")
    if not passed:
        raise SystemExit("Frozen gate failure; retain all rows.")


if __name__ == "__main__":
    main()
