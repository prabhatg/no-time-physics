"""Agent A's blind PROBE-0038 fringe and count forecasts."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean
import sys

import numpy as np
from scipy.optimize import minimize_scalar


BINS = 256
CHANNELS = ("Z", "L", "V")
MIN_CONTRAST = 0.15
COMPETING_PEAK_FRACTION = 0.95
RESOLVABLE_SEPARATION = 1 / BINS


def require_fields(record, fields):
    if not isinstance(record, dict) or record.keys() != fields:
        raise ValueError("Unexpected fields in public packet")


def unique_keys(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise ValueError("Duplicate field in public packet")
    return record


def is_count(value):
    return type(value) is int and value >= 0


def fringe_counts(counts):
    if not isinstance(counts, list) or len(counts) != BINS or not all(map(is_count, counts)):
        raise ValueError("A fringe must contain 256 nonnegative counts in physical bin order")
    return np.asarray(counts, dtype=float)


class FringeReader:
    """Use only a public band and physical bin order to fit the carrier."""

    def __init__(self, band):
        low, high = band
        if not 0 < low < high < 0.5:
            raise ValueError("The calibrated band must lie inside (0, 0.5) cycles per bin")
        self.bin = np.arange(BINS, dtype=float) - (BINS - 1) / 2
        self.grid = np.linspace(low, high, math.ceil((high - low) * BINS * 32) + 1)
        angles = 2 * math.pi * self.grid[:, None] * self.bin
        self.cosines = np.cos(angles)
        self.sines = np.sin(angles)
        self.cosines -= self.cosines.mean(axis=1, keepdims=True)
        self.sines -= self.sines.mean(axis=1, keepdims=True)
        self.cos_norm = np.einsum("ij,ij->i", self.cosines, self.cosines)
        self.sin_norm = np.einsum("ij,ij->i", self.sines, self.sines)
        self.dot = np.einsum("ij,ij->i", self.cosines, self.sines)
        self.determinant = self.cos_norm * self.sin_norm - self.dot**2

    def fit(self, counts, frequency):
        angle = 2 * math.pi * frequency * self.bin
        design = np.column_stack((np.ones(BINS), np.cos(angle), np.sin(angle)))
        baseline, cosine, sine = np.linalg.lstsq(design, counts, rcond=None)[0]
        residual = counts - design @ (baseline, cosine, sine)
        return float(residual @ residual), (baseline, cosine, sine)

    def read(self, counts):
        try:
            y = fringe_counts(counts)
        except ValueError as error:
            return {"refused": str(error)}
        if not np.any(y) or np.ptp(y) == 0:
            return {"refused": "No fringe contrast"}
        res = y - np.mean(y)
        cos = self.cosines @ res
        sin = self.sines @ res
        power = (self.sin_norm * cos**2 - 2 * self.dot * cos * sin + self.cos_norm * sin**2)
        power /= self.determinant
        best = int(np.argmax(power))
        if best in (0, len(self.grid) - 1):
            return {"refused": "Carrier at calibrated band edge"}
        result = minimize_scalar(
            lambda f: self.fit(y, f)[0],
            method="bounded",
            bounds=(self.grid[best - 1], self.grid[best + 1]),
            options={"xatol": 1e-12},
        )
        frequency = float(result.x)
        if not result.success:
            return {"refused": "Carrier fit did not converge"}
        _, (baseline, cosine, sine) = self.fit(y, frequency)
        if baseline <= 0 or math.hypot(cosine, sine) / baseline < MIN_CONTRAST:
            return {"refused": "Fitted carrier contrast below 0.15"}

        peaks = np.flatnonzero((power[1:-1] >= power[:-2]) & (power[1:-1] >= power[2:])) + 1
        peaks = np.concatenate(([0], peaks, [len(self.grid) - 1]))
        distinct = np.abs(self.grid[peaks] - frequency) >= RESOLVABLE_SEPARATION
        if np.any(power[peaks[distinct]] >= COMPETING_PEAK_FRACTION * power[best]):
            return {"refused": "Unresolved competing in-band carrier"}
        return {"frequency": frequency}

    def phase_step(self, before, after):
        first, second = self.read(before), self.read(after)
        if "refused" in first or "refused" in second:
            return None
        frequency = (first["frequency"] + second["frequency"]) / 2
        _, (_, c1, s1) = self.fit(fringe_counts(before), frequency)
        _, (_, c2, s2) = self.fit(fringe_counts(after), frequency)
        phase = math.atan2(-s2, c2) - math.atan2(-s1, c1)
        return math.remainder(phase, 2 * math.pi)

    def route_scales(self, row):
        reference = self.read(row["reference_fringe"])
        if "refused" in reference:
            return {"refused": f"Reference: {reference['refused']}"}
        scales = []
        for index, fringe in enumerate(row["fringe"], start=1):
            gate = self.read(fringe)
            if "refused" in gate:
                return {"refused": f"Gate {index}: {gate['refused']}"}
            scales.append(gate["frequency"] / reference["frequency"])
        return scales


def summarize_calibration(rows):
    for row in rows:
        require_fields(row, {"counts", "cycles", "sign", "survived", "trials",
                             "fringe", "fringe_phase_step"})
        require_fields(row["counts"], set(CHANNELS))
        if (row["sign"] not in (-1, 1) or not math.isfinite(row["cycles"])
                or not all(map(is_count, row["counts"].values()))
                or not 0 < row["survived"] <= row["trials"]):
            raise ValueError("Invalid public calibration")
    exposure = {channel: mean(row["counts"][channel] for row in rows) for channel in CHANNELS}
    if any(value <= 0 for value in exposure.values()):
        raise ValueError("Zero reference exposure")
    rates = {}
    for sign in (-1, 1):
        signed = [row for row in rows if row["sign"] == sign]
        rates[sign] = (
            mean(row["cycles"] for row in signed),
            mean(-math.log(row["survived"] / row["trials"]) for row in signed),
        )
    return exposure, rates


def ratio(numerators, denominators):
    if any(count == 0 for count in denominators):
        return {"refused": "Zero count-ratio denominator"}
    return [a / b for a, b in zip(numerators, denominators)]


def clock_call(scales, signs, rates):
    if isinstance(scales, dict):
        return scales.copy()
    return {
        "cycles": math.fsum(a * rates[s][0] for a, s in zip(scales, signs)),
        "hazard": math.fsum(a * rates[s][1] for a, s in zip(scales, signs)),
        "route_interval_units": math.fsum(scales),
    }


def forecast(packet):
    require_fields(packet, {"calibration", "reference_band", "routes"})
    exposure, rates = summarize_calibration(packet["calibration"])
    reader = FringeReader(packet["reference_band"])
    calls = {}
    for row in packet["routes"]:
        require_fields(row, {"id", "sign", "trials", "counts", "fringe", "reference_fringe"})
        require_fields(row["counts"], set(CHANNELS))
        run_id, signs = row["id"], row["sign"]
        if not isinstance(run_id, str) or not run_id or run_id in calls:
            raise ValueError("Opaque route IDs must be nonempty and unique")
        if (len(signs) != 4 or any(sign not in (-1, 1) for sign in signs)
                or not is_count(row["trials"]) or row["trials"] == 0
                or any(len(counts) != 4 or not all(map(is_count, counts))
                       for counts in row["counts"].values())):
            calls[run_id] = {"refused": "Invalid public route counts, signs, or cohort"}
            continue

        z, line, volume = ([n / exposure[c] for n in row["counts"][c]] for c in CHANNELS)
        scales = reader.route_scales(row) if len(row["fringe"]) == 4 else {
            "refused": "Expected four gate fringes"
        }
        fringe_call = clock_call(scales, signs, rates)
        if "refused" not in fringe_call:
            fringe_call["scales"] = scales
        calls[run_id] = {
            "F": fringe_call,
            "E1": clock_call(ratio(volume, line), signs, rates),
            "E2": clock_call(ratio(line, z), signs, rates),
            "volume_only": clock_call([math.sqrt(n) for n in volume], signs, rates),
        }
    return {"calls": calls}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("public_packet", type=Path)
    parser.add_argument("forecasts", type=Path)
    parser.add_argument("--phase-step-diagnostics", action="store_true")
    args = parser.parse_args()
    packet = json.loads(args.public_packet.read_bytes(), object_pairs_hook=unique_keys)
    calls = forecast(packet)
    text = json.dumps(calls, indent=2, sort_keys=True, allow_nan=False)
    args.forecasts.write_text(text + "\n", encoding="utf-8")
    if args.phase_step_diagnostics:
        reader = FringeReader(packet["reference_band"])
        steps = [reader.phase_step(row["fringe"], row["fringe_phase_step"])
                 for row in packet["calibration"]]
        print(json.dumps({"calibration_phase_steps_rad": steps}), file=sys.stderr)


if __name__ == "__main__":
    main()
