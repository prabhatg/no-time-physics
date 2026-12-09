"""Agent B · PROBE-0001 · sealed generator of hidden settings and apparatus truth.

Usage: python3 make_hidden.py OUT.json [--rehearsal]

The scored file draws its seed and salt from the operating system and is never committed
in the clear before scoring; only its SHA-256 is published.  --rehearsal writes a public,
unscored commissioning configuration with a fixed seed and different marker phases.
"""
import json
import secrets
import sys
import numpy as np

MEMBERS = ["U-E", "U-K1", "U-K2", "U-D", "U-K2q", "U-Dq", "P-E", "P-K", "O-E", "O-K"]


def build(seed, salt, rehearsal):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(7,))))
    n = rng.standard_normal
    if rehearsal:
        phi1, phi2, phi3, phi4 = 3.0, 1.0, -1.0, 2.0
    else:
        phi1 = float(rng.uniform(2.3, 2.9))
        phi2 = float(rng.uniform(1.1, 1.5))
        phi3 = -float(rng.uniform(1.9, 2.5))
        phi4 = float(rng.uniform(1.0, 3.0))
    eta_u = 0.02
    eta_p = float(np.arccos(0.4) + 0.004 * n())
    eta_o = float(np.pi / 2 + 0.004 * n())
    spec = {
        "U-E": dict(eta=eta_u, phi=float(0.006 * n())),
        "U-K1": dict(eta=eta_u, phi=phi1),
        "U-K2": dict(eta=eta_u, phi=phi2),
        "U-D": dict(eta=eta_u, phi=phi2, mixture=True),
        "U-K2q": dict(eta=eta_u, phi=phi2, compensator=True),
        "U-Dq": dict(eta=eta_u, phi=phi2, mixture=True, compensator=True),
        "P-E": dict(eta=eta_p, phi=float(0.006 * n())),
        "P-K": dict(eta=eta_p, phi=phi3),
        "O-E": dict(eta=eta_o, phi=float(0.006 * n())),
        "O-K": dict(eta=eta_o, phi=phi4),
    }
    order = rng.permutation(len(MEMBERS))
    settings = {}
    for slot, idx in enumerate(order):
        member = MEMBERS[idx]
        entry = dict(member=member, tomogram_class=member[0], arm_kick=float(0.02 * n()), **spec[member])
        settings["H%02d" % (slot + 1)] = entry
    shared = float(0.012 * n())
    truth = {
        "reader": {
            "common_dropout": float(0.0009 * (1 + 0.1 * n())),
            "port_miss_given_recoil": [float(0.023 * (1 + 0.05 * n())), float(0.030 * (1 + 0.05 * n()))],
            "port_flip_bright_to_dark": float(0.0026 * (1 + 0.1 * n())),
            "port_flip_dark_to_bright": float(0.0034 * (1 + 0.1 * n())),
            "recoil_miss_given_port_record": [float(0.036 * (1 + 0.05 * n())), float(0.039 * (1 + 0.05 * n())), float(0.037 * (1 + 0.05 * n()))],
            "recoil_false_positive": float(0.0017 * (1 + 0.1 * n())),
            "recoil_false_negative": float(0.0055 * (1 + 0.1 * n())),
            "crosstalk_dark_to_recoil": float(0.0014 * (1 + 0.1 * n())),
        },
        "contacts": {
            "upper": [[float(0.010 * n()) for _ in range(2)] for _ in range(2)],
            "lower_minus_pi": [[float(shared + 0.012 * n()) for _ in range(2)] for _ in range(2)],
        },
        "prep": {
            "bisector_theta": (lambda sym, anti: [float(np.pi / 4 + sym + anti), float(np.pi / 4 + sym - anti)])(0.003 * n(), 0.003 * n()),
            "aligned_theta": [float(abs(0.003 * n())), float(abs(0.003 * n()))],
            "antiparallel_theta": [float(np.pi - abs(0.02 * n())), float(np.pi - abs(0.02 * n()))],
            "spread_rms": 0.004,
            "depol": float(0.0012 * (1 + 0.1 * n())),
            "switch_p1": float(0.5 + 0.003 * n()),
        },
        "phase": {"jitter_rms": 0.05, "drift_rms": 0.025, "drift_tau": 4000.0, "offset_sd": 0.015},
        "shifter": {"chi0": float(0.05 * n()), "scale": float(0.004 * n())},
        "label1_prep_fidelity": 0.9999,
        "compensator": float(np.pi / 2 + 0.01 * n()),
    }
    controls = {
        "C1_aligned": dict(prep="aligned", marker=dict(eta=eta_o, phi=0.0, arm_kick=float(0.02 * n())),
                           description="aligned source and probe through both contacts with the orthogonal-marker hardware; null for both rules"),
        "C2_sham": dict(prep="bisector", marker=None,
                        description="bisector preparation, both contacts, marker coupling shuttered (inert, mechanically equivalent); coherent rule gives a closed echo, fixed-record rival gives the orthogonal row"),
        "C3_single": dict(prep="bisector", marker=None, contacts=[True, False],
                          description="bisector preparation, first contact only; single-contact positive control (T520 values at ideal settings)"),
    }
    return {"lane": "PROBE-0001", "agent": "B", "rehearsal": rehearsal, "salt": salt, "seed": str(seed), "J": 1,
            "truth": truth, "settings": settings, "controls": controls}


if __name__ == "__main__":
    rehearsal = "--rehearsal" in sys.argv
    seed = 20261209 if rehearsal else secrets.randbits(120)
    salt = "public-rehearsal" if rehearsal else secrets.token_hex(32)
    with open(sys.argv[1], "w") as out:
        json.dump(build(seed, salt, rehearsal), out, indent=1)
        out.write("\n")
    print("wrote", sys.argv[1], "(rehearsal)" if rehearsal else "(scored, sealed)")
