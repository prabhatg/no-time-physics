"""Agent B · PROBE-0021 · sealed generator of hidden matched pairs of holds, the hidden law, and apparatus truth.

Usage: python3 make_hidden_pair.py OUT.json [--rehearsal signed|rectified | --seed N [--law signed|rectified]]

Eight pairs of holds.  Both members of a pair have the same Ramsey magnitude.  Six pairs have opposite field
sign; two control pairs have the same sign.  Which are which is hidden: the evaluator reads it from the Ramsey clock.

The hidden law is drawn with equal probability:
  signed     the echo phase is rho times the signed Ramsey phase (the law T582 supports);
  rectified  the echo phase is rho * s(|phi|) * |phi|, a function of the unsigned magnitude only.  s = +1 up to
             0.65 rad, so every reference hold calibrates exactly as under the signed law.  Above that, s takes for
             each magnitude the field sign of one member of the pair chosen at random: on any schedule with one hold
             per magnitude, as in T582, this law is indistinguishable from the signed one.
"""
import json
import secrets
import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REFERENCE_CEILING = 0.65


def build(seed, salt, rehearsal, law=None):
    import make_hidden
    base = make_hidden.build(seed, salt, bool(rehearsal))
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(21,))))
    truth = base["truth"]
    if law is None:
        law = "signed" if rng.random() < 0.5 else "rectified"
    truth["hold"] = {"rho": float(rng.uniform(2.2, 2.6)), "field_noise": 0.005, "law": law,
                     "ramsey": {"contrast": float(rng.uniform(0.975, 0.992)), "phase_offset": float(0.01 * rng.standard_normal()), "missing": float(rng.uniform(0.025, 0.035))}}
    reference = {"R0": {"ramsey_phase": 0.0}}
    for i, x in enumerate((0.12, 0.24, 0.36, 0.48, 0.60)):
        reference["R%d" % (i + 1)] = {"ramsey_phase": float(x * (1 + 0.03 * rng.standard_normal()))}
    magnitudes = rng.uniform(0.3, 2.0, 8)
    kinds = np.array(["opposite"] * 6 + ["same"] * 2)
    rng.shuffle(kinds)
    slots = rng.permutation(16)
    settings, pairs = {}, {}
    for k in range(8):
        first = 1.0 if rng.random() < 0.5 else -1.0
        signs = (first, -first) if kinds[k] == "opposite" else (first, first)
        mimic = signs[int(rng.integers(2))]
        s = 1.0 if magnitudes[k] <= REFERENCE_CEILING else mimic
        labels = ["H%02d" % (slots[2 * k + j] + 1) for j in (0, 1)]
        pairs["P%d" % (k + 1)] = sorted(labels)
        for lab, sg in zip(labels, signs):
            phase = float(sg * magnitudes[k])
            settings[lab] = {"ramsey_phase": phase, "field_sign": int(sg), "pair": "P%d" % (k + 1), "pair_kind": str(kinds[k]),
                             "echo_drive": phase if law == "signed" else float(s * magnitudes[k])}
    return {"lane": "PROBE-0021", "agent": "B", "rehearsal": bool(rehearsal), "salt": salt, "seed": str(seed), "J": 1,
            "truth": truth, "reference_holds": reference, "settings": settings, "pairs": pairs}


if __name__ == "__main__":
    args = sys.argv[2:]
    law = args[args.index("--law") + 1] if "--law" in args else None
    if "--rehearsal" in args:
        law = args[args.index("--rehearsal") + 1]
        seed, salt, rehearsal = (20261221 if law == "signed" else 20261222), "public-rehearsal", True
    elif "--seed" in args:
        seed, salt, rehearsal = int(args[args.index("--seed") + 1]), "coverage-study", False
    else:
        seed, salt, rehearsal = secrets.randbits(120), secrets.token_hex(32), False
    json.dump(build(seed, salt, rehearsal, law), open(sys.argv[1], "w"), indent=1)
    print("wrote", sys.argv[1])
