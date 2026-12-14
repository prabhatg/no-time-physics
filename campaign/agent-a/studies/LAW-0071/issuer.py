"""Issue an opaque causal graph and a separately indexed exact benchmark."""

import argparse
import json
import random
from fractions import Fraction as F
from pathlib import Path

SEED = 711207
K = F(1, 8192 * 16)
FIXTURE = {"k": str(K), "phase_gain": "7/4", "hazard_gain": "9/8"}


def dump(path, value):
    with path.open("x") as file:
        json.dump(value, file, sort_keys=True, separators=(",", ":"), allow_nan=False)
        file.write("\n")


def uid(rng):
    return f"{rng.getrandbits(48):012x}"


def apparatus(rng, length):
    nodes, witness = [], []
    a, b = uid(rng), uid(rng)
    nodes.extend([(a, "initial", "source"), (b, "initial", "load")])
    outgoing = [uid(rng) for _ in range(length)]
    incoming = [uid(rng) for _ in range(length)]
    nodes.extend((tag, "initial", "vacuum") for tag in outgoing + incoming)
    mark = uid(rng)
    witness.append((mark, None, a, b, outgoing, incoming))
    order = [mark]
    for _ in range(2 * length + 8):
        next_a, next_b = uid(rng), uid(rng)
        nodes.extend([(next_a, "scatter", "source", a, incoming[0]),
                      (next_b, "scatter", "load", b, outgoing[-1])])
        right, left = [next_a], []
        for previous in outgoing[:-1]:
            node = uid(rng)
            nodes.append((node, "relay", previous))
            right.append(node)
        for previous in incoming[1:]:
            node = uid(rng)
            nodes.append((node, "relay", previous))
            left.append(node)
        left.append(next_b)
        next_mark = uid(rng)
        witness.append((next_mark, mark, next_a, next_b, right, left))
        order.append(next_mark)
        a, b, mark, outgoing, incoming = next_a, next_b, next_mark, right, left
    rng.shuffle(nodes)
    rng.shuffle(witness)
    return {"nodes": nodes, "witness": witness}, order


def elastic_from_velocity(rotor, wave, rotor_inertia, wave_inertia):
    center = (rotor + wave) / (rotor_inertia + wave_inertia)
    # Reflect both relative velocities about their center-of-inertia velocity.
    return (rotor_inertia * (2 * center - rotor / rotor_inertia),
            wave_inertia * (2 * center - wave / wave_inertia))


def bench_read(momentum, wave_inertia):
    field_energy = momentum**2 / (2 * wave_inertia)
    return list(map(str, (
        momentum, field_energy, -7 * K * field_energy / 4, -9 * K * field_energy / 8,
        K * (2 * field_energy - 4 * momentum), K * (2 * field_energy + 4 * momentum),
    )))


def benchmark(case, marks, length):
    i, m, z = (F(case[key]) for key in ("source_I", "load_I", "cell_I"))
    p0 = F(case["initial"])
    source, load = p0, F(0)
    right, left = [F(0)] * length, [F(0)] * length
    near, far = case["near"], case["far"]
    observations = {}
    for n, mark in enumerate(marks):
        guide = [*right, *left]
        energy = source**2/(2*i) + load**2/(2*m) + sum(p**2/(2*z) for p in guide)
        observations[mark] = {
            "source": str(source), "load": str(load), "energy": str(energy),
            "angular": str(source + load + sum(guide)),
            "near_forward": bench_read(right[near], z), "near_return": bench_read(left[near], z),
            "far_forward": bench_read(right[far], z), "far_return": bench_read(left[far], z),
        }
        if n + 1 < len(marks):
            source, radiated = elastic_from_velocity(source, left[0], i, z)
            load, reflected = elastic_from_velocity(load, right[-1], m, z)
            right, left = [radiated, *right[:-1]], [*left[1:], reflected]
    decay = (i-z)/(i+z)
    first_wave = 2*z*p0/(i+z)
    reflected = (z-m)*first_wave/(z+m)
    return {
        "observations": observations, "length": length,
        "load_rank": length + 1, "return_rank": 2*length + 1, "near_rank": 2*length - near,
        "far_rank": 2*length - far, "near_launch_rank": near + 1, "far_launch_rank": far + 1,
        "first_load": str(2*m*first_wave/(m+z)), "reflected": str(reflected),
        "open_early": [str(p0 * decay**n) for n in range(2*length + 1)],
        "open_source": str(p0 * decay**(2*length + 1)),
        "source_extra": str(2*i*reflected/(i+z)),
        "energy": str(p0**2/(2*i)), "angular": str(p0),
    }


def issue(public, vault):
    rng = random.Random(SEED)
    templates, mark_order = {}, {}
    for length in range(3, 9):
        template = uid(rng)
        graph, marks = apparatus(rng, length)
        templates[template] = graph
        mark_order[length] = template, marks
    cases, targets, pairs, mirrors, zeros = [], {}, [], [], []

    def make(spec, length):
        case = {**spec, "id": uid(rng)}
        cases.append(case)
        targets[case["id"]] = benchmark(case, mark_order[length][1], length)
        return case["id"]

    for index in range(24):
        length = 3 + index % 6
        z, ratio = rng.randint(2, 5), rng.randint(2, 4)
        near = rng.randrange(length // 2)
        far = rng.randrange((length + 1) // 2, length)
        case = {
            "template": mark_order[length][0],
            "source_I": str(z + rng.randint(3, 9)),
            "cell_I": str(z),
            "initial": rng.choice([-1, 1]) * rng.randint(6, 19),
            "near": near, "far": far,
        }
        heavy = {**case, "load_I": str(z * ratio)}
        low = {**case, "load_I": str(F(z, ratio))}
        positive = make(heavy, length)
        pairs.append([positive, make(low, length)])
        if index < 8:
            mirrors.append([positive, make({**heavy, "initial": -case["initial"]}, length)])
            zeros.append(make({**heavy, "initial": 0}, length))
    rng.shuffle(cases)
    dump(public, {"fixture": FIXTURE, "templates": templates, "cases": cases})
    dump(vault, {"targets": targets, "pairs": pairs, "mirrors": mirrors, "zeros": zeros})
    vault.chmod(0o600)


if __name__ == "__main__":
    arg = argparse.ArgumentParser()
    arg.add_argument("public", type=Path)
    arg.add_argument("vault", type=Path)
    args = arg.parse_args()
    issue(args.public, args.vault)
