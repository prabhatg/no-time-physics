"""Issue apparatus records and a separately sealed continuum reference."""

import argparse
import json
import math
import random
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

G = 1 / 8192
SEED = 691207
PHASE_BASE, SURVIVAL_BASE = 0.3, 0.68
RAMSEY, DECAY = 7 / 4, 9 / 8
SOURCES = [(2, 2, 2), (3, 2, 4), (2, 4, 2), (4, 3, 6), (5, 3, 4), (3, 5, 4)]


def write_json(path, content):
    with path.open("x") as output:
        json.dump(content, output, sort_keys=True, indent=2, allow_nan=False)
        output.write("\n")


def fixture():
    step = -1 / 256
    return {
        "step": step,
        "phase_zero": PHASE_BASE,
        "phase_known": PHASE_BASE + RAMSEY * step,
        "survival_zero": SURVIVAL_BASE,
        "survival_known": SURVIVAL_BASE * math.exp(-DECAY * step),
    }


def outline(ax, ay):
    return [(-ax, -ay, 0), (ax, -ay, 0), (ax, ay, 0), (-ax, ay, 0), (-ax, -ay, 0)]


def translated(site, offset):
    return [a + b for a, b in zip(site, offset, strict=True)]


def links(ax, ay, count, sign, offset, rng):
    records = []
    corners = outline(ax, ay)
    for start, end in zip(corners, corners[1:]):
        extent = sum(abs(b - a) for a, b in zip(start, end, strict=True))
        step = [(b - a) // extent for a, b in zip(start, end, strict=True)]
        vertex = translated(start, offset)
        forward, reverse = count * (1 + sign) // 2, count * (1 - sign) // 2
        for _ in range(extent):
            next_vertex = translated(vertex, step)
            if vertex < next_vertex:
                records.append([vertex, next_vertex, forward, reverse])
            else:
                records.append([next_vertex, vertex, reverse, forward])
            vertex = next_vertex
    rng.shuffle(records)
    return records


def continuum(ax, ay, count, sign, near, far, b, extent, order):
    nodes, weights = leggauss(order)
    corners = np.array(outline(ax, ay))
    potential_shift, scalar_gradient, circulation = 0.0, 0.0, 0.0
    for start, end in zip(corners, corners[1:]):
        direction = end - start
        length = np.linalg.norm(direction)
        position = start + (nodes[:, None] + 1) * direction / 2
        edge_weights = weights * length / 2
        distances = lambda probe: np.linalg.norm(position - np.array(probe), axis=1)
        potential_shift += 4 * count * (edge_weights @ (1 / distances(near) - 1 / distances(far)))
        dx_start, dx_end = -extent - position[:, 0], extent - position[:, 0]
        dy = b - position[:, 1]
        transverse_squared = dy**2 + position[:, 2]**2
        radius_start = np.sqrt(dx_start**2 + transverse_squared)
        radius_end = np.sqrt(dx_end**2 + transverse_squared)
        dy_integrated = -dy / transverse_squared * (dx_end / radius_end - dx_start / radius_start)
        dx_integrated = 1 / radius_end - 1 / radius_start
        scalar_gradient += 4 * count * (edge_weights @ dy_integrated)
        jx, jy = sign * count * direction[:2] / length
        circulation += edge_weights @ (jy * dx_integrated - jx * dy_integrated)
    progress = -G * potential_shift
    even, odd = 2 * G * scalar_gradient, 4 * G * circulation
    return {
        "phase_delta": float(RAMSEY * progress),
        "hazard_delta": float(DECAY * progress),
        "survival": float(SURVIVAL_BASE * math.exp(-DECAY * progress)),
        "even": float(even),
        "odd": float(odd),
        "plus_x": float(even + odd),
        "minus_x": float(even - odd),
    }


def issue(public, vault):
    rng = random.Random(SEED)
    cases, targets, groups = [], {}, []
    for ax, ay, count in SOURCES:
        for clearance in [4, 6, 8, 10]:
            for side in [-1, 1]:
                b = side * (ay + clearance)
                extent = rng.randint(19, 27)
                offset = [rng.randint(-8, 8) for _ in range(3)]
                near = [0, side * (ay + rng.randint(4, 8)), 0]
                far = [rng.randint(28, 33), 0, 0]
                members = {}
                signs = [-1, 0, 1] if len(groups) < 8 else [-1, 1]
                for sign in signs:
                    key = f"{rng.getrandbits(80):020x}"
                    members[str(sign)] = key
                    cases.append({
                        "id": key,
                        "anchor": offset,
                        "links": links(ax, ay, count, sign, offset, rng),
                        "near": translated(near, offset),
                        "far": translated(far, offset),
                        "ray_left": translated([-extent, b, 0], offset),
                        "ray_right": translated([extent, b, 0], offset),
                    })
                    fine = continuum(ax, ay, count, sign, near, far, b, extent, 64)
                    primary = continuum(ax, ay, count, sign, near, far, b, extent, 32)
                    targets[key] = {
                        "signal": primary,
                        "quadrature_change": max(abs(value - fine[channel]) for channel, value in primary.items()),
                        "energy": 16 * count * (ax + ay),
                        "angular_momentum_z": 8 * ax * ay * count * sign,
                        "current_control": sign == 0,
                    }
                groups.append(members)
    for group in rng.sample(groups, 16):
        signal = targets[group["1"]]["signal"]
        group["bypass"] = {channel: round(signal[channel] * 10**12) for channel in (
            "phase_delta", "hazard_delta", "even", "odd",
        )}
    rng.shuffle(cases)
    write_json(public, {"fixture": fixture(), "cases": cases})
    write_json(vault, {"targets": targets, "groups": groups})
    vault.chmod(0o600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    issue(args.public, args.vault)
