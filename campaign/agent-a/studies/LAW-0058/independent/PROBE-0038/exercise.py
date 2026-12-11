"""Synthetic fixtures only. No PROBE-0038 holdout data."""
import json
import math
from pathlib import Path

import numpy as np

from predict import FringeReader, forecast

rng = np.random.default_rng(383901)
bins = np.arange(256)
reader = FringeReader([0.05, 0.25])


def waveform(frequency, phase=0.4, visibility=0.8):
    return np.rint(1600 * (1 + visibility * np.cos(2 * np.pi * frequency * bins + phase))).astype(int).tolist()


def detected(frequency, phase, direction, background=400, dead_time=0.002):
    arrivals = 400 * (1 + 0.8 * np.cos(2 * np.pi * frequency * bins + phase)) + background
    counts = [0] * len(bins)
    next_available = -math.inf
    for step, index in enumerate(bins[::direction]):
        times = np.sort(rng.random(rng.poisson(arrivals[index]))) + step
        for arrival in times:
            if arrival >= next_available:
                counts[index] += 1
                next_available = arrival + dead_time
    return counts


def measure(gate, reference, ratio):
    a, b = reader.read(gate), reader.read(reference)
    if "refused" in a or "refused" in b:
        return None
    return (a["frequency"] / b["frequency"]) / ratio - 1


errors = []
for trial in range(20):
    gate_direction = 1 if trial % 2 else -1
    gate = detected(0.12, rng.uniform(0, 2 * np.pi), gate_direction)
    reference = detected(0.10, rng.uniform(0, 2 * np.pi), -gate_direction)
    errors.append(measure(gate, reference, 1.2))
observed = [abs(error) for error in errors if error is not None]
assert observed and max(observed) < 0.01
clean = measure(waveform(0.12), waveform(0.1), 1.2)
assert abs(clean) < 0.0001
for common in (1.2, 1 / 1.2):
    assert abs(measure(waveform(0.12 * common), waveform(0.10 * common), 1.2)) < 0.0001
assert "refused" in reader.read(waveform(0.12, visibility=0.05))
mixed = np.rint(1600 * (1 + 0.25 * np.cos(2*np.pi*0.10*bins)
                       + 0.25 * np.cos(2*np.pi*0.20*bins))).astype(int).tolist()
assert reader.read(mixed) == {"refused": "Unresolved competing in-band carrier"}
assert "refused" in reader.read(waveform(0.25))
phase_error = math.remainder(
    reader.phase_step(waveform(0.1, 0.4), waveform(0.1, 0.4 + np.pi / 2)) - np.pi / 2,
    2 * np.pi,
)
# Integer quantization changes each synthetic sample by up to half a count.
assert abs(phase_error) < 0.001
counts = {"Z": 250000, "L": 200000, "V": 300000}
cal = [
    {"counts": counts, "cycles": 100 * (1 + 0.05 * sign), "sign": sign, "trials": 1000000,
     "survived": int(1000000 * math.exp(-0.2 * (1 - 0.1 * sign))),
     "fringe": waveform(0.1), "fringe_phase_step": waveform(0.1, 0.4 + np.pi / 2)}
    for sign in (-1, 1)
]
route = {"id": "training-A", "sign": [-1, 1, 1, -1], "trials": 1000000,
         "counts": {name: [n]*4 for name, n in counts.items()},
         "fringe": [waveform(f) for f in (0.1, 0.12, 0.09, 0.1)],
         "reference_fringe": waveform(0.1)}
low = {**route, "id": "training-low", "fringe": [waveform(0.12, visibility=0.05)] + route["fringe"][1:]}
packet = {"calibration": cal, "reference_band": [0.05, 0.25],
          "routes": [route, {**route, "id": "training-B"}, low]}
calls = forecast(packet)["calls"]
assert calls["training-A"] == calls["training-B"]
assert set(calls["training-A"]["F"]) == {"cycles", "hazard", "route_interval_units", "scales"}
assert "refused" in calls["training-low"]["F"] and "refused" not in calls["training-low"]["E2"]
Path("synthetic-public.json").write_text(json.dumps(packet))
print(json.dumps({"combined_stress_accepted": len(observed), "combined_stress_total": len(errors),
                  "max_relative_error_accepted":max(observed), "clean_phase_error_radians":phase_error,
                  "harmonic_edge_low_contrast_and_join_id_checks":"passed"}, indent=2))
