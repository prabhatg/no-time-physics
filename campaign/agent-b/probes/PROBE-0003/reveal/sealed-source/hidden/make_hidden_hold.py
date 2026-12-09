"""Agent B · PROBE-0003 · sealed generator of hidden holds and apparatus truth.

Usage: python3 make_hidden_hold.py OUT.json [--rehearsal | --seed N]
"""
import json
import secrets
import sys
import numpy as np

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def build(seed, salt, rehearsal):
    import make_hidden
    base = make_hidden.build(seed, salt, rehearsal)          # reader, contacts, preparation, arm phase, shifter truths
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(11,))))
    truth = base["truth"]
    truth["hold"] = {"rho": float(rng.uniform(2.2, 2.6)), "field_noise": 0.005,
                     "ramsey": {"contrast": float(rng.uniform(0.975, 0.992)), "phase_offset": float(0.01 * rng.standard_normal()), "missing": float(rng.uniform(0.025, 0.035))}}
    reference = {"R0": {"ramsey_phase": 0.0}}
    for i, x in enumerate((0.12, 0.24, 0.36, 0.48, 0.60)):
        reference["R%d" % (i + 1)] = {"ramsey_phase": float(x * (1 + 0.03 * rng.standard_normal()))}
    magnitudes = rng.uniform(0.3, 2.0, 12)
    signs = np.array([1.0] * 9 + [-1.0] * 3)
    rng.shuffle(signs)
    order = rng.permutation(12)
    settings = {"H%02d" % (slot + 1): {"ramsey_phase": float(signs[i] * magnitudes[i]), "field_sign": int(signs[i])} for slot, i in enumerate(order)}
    return {"lane": "PROBE-0003", "agent": "B", "rehearsal": rehearsal, "salt": salt, "seed": str(seed), "J": 1,
            "truth": truth, "reference_holds": reference, "settings": settings}


if __name__ == "__main__":
    rehearsal = "--rehearsal" in sys.argv
    seed = 20261211 if rehearsal else secrets.randbits(120)
    salt = "public-rehearsal" if rehearsal else secrets.token_hex(32)
    if "--seed" in sys.argv:
        seed, salt = int(sys.argv[sys.argv.index("--seed") + 1]), "coverage-study"
    json.dump(build(seed, salt, rehearsal), open(sys.argv[1], "w"), indent=1)
    print("wrote", sys.argv[1])
