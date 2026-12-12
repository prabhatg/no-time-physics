"""Transform directional carrier ledgers into local fields and readouts."""

import argparse
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

# Reuse the audited unit kernel from LAW-0068. The archive carries this exact dependency.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "LAW-0068"))
from forecast import HALF_BOX, unit_source

G = 1 / 8192


def signature(items):
    return hashlib.sha256(json.dumps(items, separators=(",", ":")).encode()).hexdigest()


def source_ledger(records, anchor, pitch):
    energy_edges, current_edges = [], []
    endpoint_weights = defaultdict(lambda: [0, 0, 0])
    vertex_flow = defaultdict(int)
    vertex_stress = defaultdict(lambda: [0, 0, 0])
    energy = 0
    momentum = [0, 0, 0]
    angular_momentum_z = 0
    seen = set()
    subedges = round(1 / pitch)
    for first, second, forward, reverse in sorted(records):
        if first >= second or forward < 0 or reverse < 0:
            raise ValueError("Expected canonical unit edges with nonnegative counts")
        source = tuple(a - b for a, b in zip(first, anchor, strict=True))
        target = tuple(a - b for a, b in zip(second, anchor, strict=True))
        direction = tuple(b - a for a, b in zip(source, target, strict=True))
        if sum(abs(component) for component in direction) != 1 or direction[2] != 0:
            raise ValueError("Expected an axis-aligned unit edge in the xy plane")
        if (source, target) in seen:
            raise ValueError("Repeated source edge")
        seen.add((source, target))
        total, signed = forward + reverse, forward - reverse
        energy += 4 * total
        energy_edges.append((source, target, 4 * total))
        current_edges.append((source, target, signed))
        impulse = [signed * component for component in direction]
        momentum = [a + b for a, b in zip(momentum, impulse, strict=True)]
        angular_momentum_z += source[0] * impulse[1] - source[1] * impulse[0]
        vertex_flow[source] += signed
        vertex_flow[target] -= signed
        for axis, component in enumerate(direction):
            vertex_stress[source][axis] += total * component
            vertex_stress[target][axis] -= total * component
        origin = tuple(coordinate * subedges for coordinate in source)
        for cut in range(subedges):
            for endpoint in (cut, cut + 1):
                site = tuple(a + endpoint * b for a, b in zip(origin, direction, strict=True))
                weights = endpoint_weights[site]
                weights[0] += 4 * total
                weights[1] += impulse[0]
                weights[2] += impulse[1]
    weights = sorted(endpoint_weights.items())
    sites = np.array([site for site, _ in weights])
    sources = G * pitch / 2 * np.array([value for _, value in weights])
    audit = {
        "energy": energy,
        "momentum": momentum,
        "angular_momentum_z": angular_momentum_z,
        "max_vertex_flow": max(abs(value) for value in vertex_flow.values()),
        "energy_map": signature(energy_edges),
        "current_map": signature(current_edges),
        "negated_current_map": signature([(a, b, -value) for a, b, value in current_edges]),
        "support_vertex_impulses": [[site, [-value for value in force]]
                                    for site, force in sorted(vertex_stress.items()) if any(force)],
    }
    return sites, sources, audit


def predict_case(case, kernel, pitch, fixture, gains):
    anchor = case["anchor"]
    sites, sources, ledger = source_ledger(case["links"], anchor, pitch)
    center = round(HALF_BOX / pitch)

    def lattice_index(point):
        return np.array([round((a - b) / pitch) for a, b in zip(point, anchor, strict=True)])

    def evaluate(probes):
        index = np.asarray(probes)[:, None, :] - sites[None, :, :] + center
        if index.min() <= 0 or index.max() >= 2 * center:
            raise ValueError("Probe falls outside the common kernel interior")
        values = kernel[index[:, :, 0], index[:, :, 1], index[:, :, 2]]
        # Accumulate in the same order regardless of the input record presentation.
        return np.sum(values[:, :, None] * sources[None, :, :], axis=1)

    near, far = evaluate([lattice_index(case[key]) for key in ("near", "far")])[:, 0]
    progress = float(far - near)
    phase, hazard = [gain * progress for gain in gains]

    x_left, y, z = lattice_index(case["ray_left"])
    x_right, y_right, z_right = lattice_index(case["ray_right"])
    if (y, z) != (y_right, z_right) or x_left >= x_right:
        raise ValueError("Expected a ray along an x-directed lane")
    x = np.arange(x_left, x_right + 1)
    grid = np.stack(np.broadcast_arrays(x[None, :], np.arange(y-1, y+2)[:, None], z), axis=-1)
    lower, middle, upper = evaluate(grid.reshape(-1, 3)).reshape(3, len(x), 3)
    scalar_gradient = (upper[:, 0] - lower[:, 0]) / (2 * pitch)
    even = 2 * pitch * np.sum((scalar_gradient[:-1] + scalar_gradient[1:]) / 2)

    # Average on each oriented edge. The two elementary cells across the strip
    # have canceling shared horizontal edges. Consecutive strips cancel across x.
    lower_links = pitch * (lower[:-1, 1] + lower[1:, 1]) / 2
    upper_links = pitch * (upper[:-1, 1] + upper[1:, 1]) / 2
    vertical_links = pitch * (lower[:, 2] + 2 * middle[:, 2] + upper[:, 2]) / 2
    cell_circulations = lower_links + vertical_links[1:] - upper_links - vertical_links[:-1]
    odd = 4 * np.sum(cell_circulations) / (2 * pitch)
    return {
        "ledger": ledger,
        "phase_delta": phase,
        "hazard_delta": hazard,
        "survival": fixture["survival_zero"] * math.exp(-hazard),
        "even": float(even),
        "odd": float(odd),
        "plus_x": float(even + odd),
        "minus_x": float(even - odd),
    }


def forecast(packet):
    f = packet["fixture"]
    gains = ((f["phase_known"] - f["phase_zero"]) / f["step"],
             -math.log(f["survival_known"] / f["survival_zero"]) / f["step"])
    output = {"gains": gains, "grids": {}}
    for pitch in (1, 0.5):
        kernel, audit = unit_source(pitch)
        result = {}
        reorder_matches = 0
        for case in packet["cases"]:
            original = predict_case(case, kernel, pitch, f, gains)
            presented = {**case, "links": case["links"][::-1]}
            reversed_records = predict_case(presented, kernel, pitch, f, gains)
            reorder_matches += original == reversed_records
            result[case["id"]] = original
        output["grids"][str(pitch)] = {"kernel": audit, "order_matches": reorder_matches,
                                        "cases": result}
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("frozen", type=Path)
    args = parser.parse_args()
    predictions = forecast(json.loads(args.public.read_text()))
    with args.frozen.open("x") as destination:
        json.dump(predictions, destination, sort_keys=True, indent=2, allow_nan=False)
        destination.write("\n")
