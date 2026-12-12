"""Generate a fresh, registered cancellation replication."""

import argparse
import random
from pathlib import Path

from issuer import FIXTURE, case, dump

SEED = 701208


def issue(public_path, target_path):
    rng = random.Random(SEED)
    public, targets, pairs = [], {}, []
    for index in range(24):
        pulse_j = 2 * rng.randint(3, 7) * (1 if index % 2 == 0 else -1)
        offset = 0 if index < 12 else (2 if index % 4 < 2 else -2)
        pulse_e = 6 * abs(pulse_j) + offset
        near = [f"approach-{n}" for n in range(rng.randint(1, 3))]
        gap = [f"middle-{n}" for n in range(rng.randint(1, 3))]
        far = [f"return-{n}" for n in range(rng.randint(1, 3))]
        prepared = {"A": [2 * rng.randint(64, 78), 2 * rng.randint(6, 12)],
                    "B": [2 * rng.randint(51, 60), 2 * rng.randint(-9, -4)]}
        group = {}
        for first, second in (("near", "far"), ("far", "near")):
            packet, truth = case(rng, prepared, [pulse_e, pulse_j], [*near, first, *gap, second, *far])
            targets[packet["id"]] = truth
            public.append(packet)
            group[first] = packet["id"]
        vanishes = ("plus_x" if pulse_j > 0 else "minus_x") if offset == 0 else None
        pairs.append({"routes": group, "vanishing_arm": vanishes, "energy_offset": offset})
    rng.shuffle(public)
    dump(public_path, {"fixture": FIXTURE, "inertia": 32, "cases": public})
    dump(target_path, {"targets": targets, "pairs": pairs})
    target_path.chmod(0o600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    issue(args.public, args.vault)
