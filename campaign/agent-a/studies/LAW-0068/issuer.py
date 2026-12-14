"""Generate the software holdout. Run separately from the forecaster."""

import argparse
import json
import math
import random
from pathlib import Path

SEED = 680126
SCALE = 1 / 4096
PHASE_GAIN = 7 / 4
DECAY_GAIN = 9 / 8
PHASE_BASE = 0.3
SURVIVAL_BASE = 0.68


def calibration():
    fixture = -1 / 256
    return {
        "known_progress_shift": fixture,
        "phase_zero": PHASE_BASE,
        "phase_fixture": PHASE_BASE + PHASE_GAIN * fixture,
        "survival_zero": SURVIVAL_BASE,
        "survival_fixture": SURVIVAL_BASE * math.exp(-DECAY_GAIN * fixture),
    }


def assembly_events(count, rng):
    events = []
    for index in range(count):
        axis = index % 3
        sign = rng.choice([-1, 1])
        p = [sign if component == axis else 0 for component in range(3)]
        events.append({"incoming": [[1, *p], [1, *(-v for v in p)]]})
    rng.shuffle(events)
    return events


def bypass(target):
    # Use a rational ADC with even signed integer deltas. All additions are exact.
    channels = ("phase_delta", "hazard_delta", "angle")
    twice = [2 * round(target[channel] * 10**12 / 2) for channel in channels]
    half = [value // 2 for value in twice]
    return {
        "digitization_units": 10**12,
        "nominal": {"true": twice, "primary_offsets": [0, 0, 0], "angle_witness_offset": 0},
        "rival_clean_witness": {"true": half, "primary_offsets": half, "angle_witness_offset": 0},
        "rival_co_response": {"true": half, "primary_offsets": half, "angle_witness_offset": half[-1]},
    }


def issue(public_path, vault_path):
    rng = random.Random(SEED)
    cases, truths = [], {}
    for mass in [0, 17, 23, 31, 38, 47, 56]:
        for impact in [5, 6, 8, 10]:
            near, far, half_length = rng.randint(5, 10), rng.randint(29, 34), rng.randint(19, 30)
            for sign in [-1, 1]:
                source = [rng.randint(-8, 8) for _ in range(3)]
                sx, sy, sz = source
                case_id = f"{rng.getrandbits(80):020x}"
                b = impact * sign
                cases.append({
                    "id": case_id,
                    "source_site": source,
                    "assemblies": assembly_events(mass, rng),
                    "near": [sx, sy + sign * near, sz],
                    "far": [sx + far, sy, sz],
                    "ray_start": [sx - half_length, sy + b, sz],
                    "ray_end": [sx + half_length, sy + b, sz],
                })
                # Integrate the isolated continuum expression analytically.
                progress = -SCALE * mass * (1 / near - 1 / far)
                angle = -4 * SCALE * mass * half_length / (b * math.hypot(half_length, b))
                truths[case_id] = {
                    "assembly_count": mass,
                    "reflection_group": f"{mass}-{impact}",
                    "phase_delta": PHASE_GAIN * progress,
                    "hazard_delta": DECAY_GAIN * progress,
                    "survival": SURVIVAL_BASE * math.exp(-DECAY_GAIN * progress),
                    "angle": angle,
                }
    positives = [key for key, target in truths.items() if target["assembly_count"]]
    for key in rng.sample(positives, 16):
        truths[key]["bypass"] = bypass(truths[key])
    rng.shuffle(cases)
    public = {"fixture": calibration(), "cases": cases}
    for path, data in [(public_path, public), (vault_path, truths)]:
        with path.open("x") as out:
            json.dump(data, out, indent=2, sort_keys=True, allow_nan=False)
            out.write("\n")
        if path == vault_path:
            path.chmod(0o600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    issue(args.public, args.vault)
