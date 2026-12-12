"""Predict from assembly events, apparatus placements and one clock fixture."""

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.fft import dstn, idstn
from scipy.integrate import trapezoid

HALF_BOX = 48
SCALE = 1 / 4096
MODELS = {"scalar": -1, "lapse": 0, "spin_two": 1}


def unit_source(pitch):
    interior = round(2 * HALF_BOX / pitch) - 1
    center = interior // 2
    rhs = np.zeros((interior,) * 3)
    rhs[center, center, center] = 4 * np.pi / pitch
    eigen = 4 * np.sin(np.pi * np.arange(1, interior + 1) / (2 * (interior + 1))) ** 2
    modes = dstn(rhs, type=1, norm="ortho")
    modes /= eigen[:, None, None] + eigen[None, :, None] + eigen[None, None, :]
    grid = np.pad(idstn(modes, type=1, norm="ortho"), 1)
    del modes
    residual = 6 * grid[1:-1, 1:-1, 1:-1] - rhs
    for axis in range(3):
        oriented = grid.swapaxes(axis, 0)
        residual.swapaxes(axis, 0)[:] -= oriented[:-2, 1:-1, 1:-1]
        residual.swapaxes(axis, 0)[:] -= oriented[2:, 1:-1, 1:-1]
    outward = sum(
        oriented[1, 1:-1, 1:-1].sum() + oriented[-2, 1:-1, 1:-1].sum()
        for oriented in (grid.swapaxes(axis, 0) for axis in range(3))
    )
    unit_flux = pitch / (4 * np.pi)
    audit = {
        "max_site_residual": float(np.max(np.abs(residual)) * unit_flux),
        "outward_flux": float(outward * unit_flux),
    }
    return grid, audit


def source_inventory(events):
    energy, momentum = 0, [0, 0, 0]
    for event in events:
        incoming = event["incoming"]
        if len(incoming) != 2:
            raise ValueError("An assembly requires two incoming carriers")
        for e, px, py, pz in incoming:
            if e != 1 or abs(px) + abs(py) + abs(pz) != 1:
                raise ValueError("Expected a unit null carrier on one bond axis")
        event_total = [sum(column) for column in zip(*incoming, strict=True)]
        if event_total != [2, 0, 0, 0]:
            raise ValueError("Stationary assembly must conserve incoming four-momentum")
        energy += event_total[0]
        momentum = [old + new for old, new in zip(momentum, event_total[1:], strict=True)]
    return energy, momentum


def read_case(case, grid, pitch, gains, fixture):
    origin = case["source_site"]

    def lattice_index(position):
        return tuple(round((coordinate - offset + HALF_BOX) / pitch)
                     for coordinate, offset in zip(position, origin, strict=True))

    energy, momentum = source_inventory(case["assemblies"])
    scaled_source = SCALE * energy / 2
    near_value = grid[lattice_index(case["near"])]
    far_value = grid[lattice_index(case["far"])]
    q = float(-scaled_source * (near_value - far_value))
    start, y, z = lattice_index(case["ray_start"])
    stop, end_y, end_z = lattice_index(case["ray_end"])
    if (y, z) != (end_y, end_z) or start >= stop:
        raise ValueError("Ray must point along +x at constant y and z")
    gradient = (grid[start:stop + 1, y + 1, z] - grid[start:stop + 1, y - 1, z]) / (2 * pitch)
    lapse_angle = float(scaled_source * trapezoid(gradient, dx=pitch))
    phase, hazard = (gain * q for gain in gains)
    return {
        "stored_energy": energy,
        "stored_momentum": momentum,
        "progress": q,
        "phase_delta": phase,
        "hazard_delta": hazard,
        "phase": fixture["phase_zero"] + phase,
        "survival": fixture["survival_zero"] * math.exp(-hazard),
        "angles": {model: (1 + gamma) * lapse_angle for model, gamma in MODELS.items()},
    }


def forecast(public):
    fixture = public["fixture"]
    step = fixture["known_progress_shift"]
    gains = (
        (fixture["phase_fixture"] - fixture["phase_zero"]) / step,
        -math.log(fixture["survival_fixture"] / fixture["survival_zero"]) / step,
    )
    output = {"calibration_gains": list(gains), "grids": {}}
    for pitch in (1, 0.5):
        grid, audit = unit_source(pitch)
        cases = {case["id"]: read_case(case, grid, pitch, gains, fixture)
                 for case in public["cases"]}
        output["grids"][str(pitch)] = {"audit": audit, "cases": cases}
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    packet = json.loads(args.public.read_text())
    output = forecast(packet)
    with args.predictions.open("x") as out:
        json.dump(output, out, indent=2, sort_keys=True, allow_nan=False)
        out.write("\n")
