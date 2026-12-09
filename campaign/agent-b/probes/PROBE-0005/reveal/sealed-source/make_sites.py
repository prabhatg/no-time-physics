"""Agent B · PROBE-0005 · sealed generator and apparatus: hidden sites, drives, speeds, stage and counter.

Usage: python3 make_sites.py DESIGN.json PUBLIC_INPUTS.json SEALED.json [--rehearsal | --seed N]

Each site is one rail with its own surveyed fiducial pair, force-to-mass ratio a in [0.8, 1.25] and drive.
Hidden survey factor: at three of the six sites of each family the fiducial unit is exactly one light-time of
the clock unit (c = 1); at the other three c = 1 + s u with u uniform in [0.015, 0.06] and s = +/-1.
Drive: K = base + pulse_P P + pulse_R R, with family values (base, pulse) R (0.15, 1.15), M (0.10, 0.45),
N (0.05, 0.12), each perturbed by 5 % per site, and 0.05 % shot-to-shot jitter.  At three of the six sites
of each family both pulse gains change by a factor 1 + s u, u uniform in [0.02, 0.08], from a hidden launch
among the first eight held-out launches onward.
Dynamics: eta = asinh(K / c), x = (c^2 / a)(cosh eta - 1), tau = 2 (c / a) eta, with M = 1.
Stage: one stage, hidden pitch and orientation, hidden zero per site; a read is zero + rint(offset + sign x /
pitch + noise) and is missing with probability 0.005.  Counter: hidden rate; a read is rint(start phase +
rate tau + noise) and is missing with probability 0.02.
Launches 01-14 of a site are calibration (both reads public); 15-30 are held out (counter public, stage sealed).
"""
import json
import secrets
import sys
import numpy as np

FAMILY = {"R": (0.15, 1.15), "M": (0.10, 0.45), "N": (0.05, 0.12)}


def main(design_path, public_path, sealed_path, rehearsal, study_seed=None):
    design = json.load(open(design_path))
    seed = 20261213 if rehearsal else secrets.randbits(120)
    salt = "public-rehearsal" if rehearsal else secrets.token_hex(32)
    if study_seed is not None:
        seed, salt = study_seed, "coverage-study"
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(5,))))
    st, ct = design["stage"], design["counter"]
    pitch = st["nominal_pitch"] * rng.uniform(0.97, 1.03)
    sign = int(rng.choice([-1, 1]))
    rate = ct["nominal_cycles_per_unit"] * rng.uniform(0.97, 1.03)

    def count(tau):
        return int(np.rint(rng.uniform(-0.5, 0.5) + rate * tau + ct["read_noise_cycles"] * rng.standard_normal()))

    public = {"lane": "PROBE-0005", "agent": "B", "kind": "counter and stage records of calibration launches, counter records of held-out launches, transfers; simulated; held-out stage counts sealed",
              "counter_transfer": {"reference_interval": ct["reference_interval"], "reference_count": count(ct["reference_interval"])}, "families": {}}
    sealed = {"lane": "PROBE-0005", "agent": "B", "rehearsal": rehearsal, "seed": str(seed), "salt": salt,
              "stage": {"pitch": pitch, "sign": sign}, "counter": {"cycles_per_unit": rate}, "families": {}}
    ns = design["sites_per_family"]
    for fam in design["families"]:
        public["families"][fam], sealed["families"][fam] = {}, {}
        off_c = np.zeros(ns, dtype=bool); off_c[rng.permutation(ns)[: ns // 2]] = True
        changed = np.zeros(ns, dtype=bool); changed[rng.permutation(ns)[: ns // 2]] = True
        for s in range(ns):
            site = "%s%d" % (fam, s + 1)
            a = float(rng.uniform(0.8, 1.25))
            c = float(1 + rng.choice([-1, 1]) * rng.uniform(0.015, 0.06)) if off_c[s] else 1.0
            base, pulse_p, pulse_r = (FAMILY[fam][0] * (1 + 0.05 * rng.standard_normal()), FAMILY[fam][1] * (1 + 0.05 * rng.standard_normal()),
                                      FAMILY[fam][1] * (1 + 0.05 * rng.standard_normal()))
            gain = float(1 + rng.choice([-1, 1]) * rng.uniform(0.02, 0.08)) if changed[s] else 1.0
            change_at = int(rng.integers(0, 8)) if changed[s] else None            # index within the held-out block
            zero, offset = int(rng.integers(2000, 9000)), float(rng.uniform(-0.5, 0.5))

            def read(x):
                return zero + int(np.rint(offset + sign * x / pitch + st["read_noise_counts"] * rng.standard_normal()))

            def block(spec):
                cmds = [(int(k[0]), int(k[1])) for k, n in spec.items() for _ in range(n)]
                return [cmds[i] for i in rng.permutation(len(cmds))]

            cal, held = block(design["calibration_commands"]), block(design["heldout_commands"])
            pub = {"home_fiducial_count": read(0.0), "unit_fiducial_count": read(1.0), "calibration": {}, "heldout": {}}
            sec = {"a": a, "c": c, "base": base, "pulse_P": pulse_p, "pulse_R": pulse_r, "late_gain": gain, "change_at_heldout_index": change_at,
                   "stage_zero": zero, "stage_offset": offset, "launches": {}}
            for i, (p, r) in enumerate(cal + held):
                label = "%s-%02d" % (site, i + 1)
                heldout = i >= len(cal)
                g = gain if (heldout and change_at is not None and i - len(cal) >= change_at) else 1.0
                k = (base + g * (pulse_p * p + pulse_r * r)) * (1 + 0.0005 * rng.standard_normal())
                eta = np.arcsinh(k / c)
                x, tau = c * c / a * (np.cosh(eta) - 1), 2 * c / a * eta
                cnt = None if rng.random() < ct["missing_probability"] else count(tau)
                stg = None if rng.random() < st["missing_probability"] else read(x)
                rec = {"command": [p, r], "counter": cnt}
                if heldout:
                    pub["heldout"][label] = rec
                else:
                    pub["calibration"][label] = dict(rec, stage_count=stg)
                sec["launches"][label] = {"K": float(k), "turn": float(x), "tau": float(tau), "pulse_gain": g, "stage_count": stg, "heldout": heldout}
            public["families"][fam][site], sealed["families"][fam][site] = pub, sec
    json.dump(public, open(public_path, "w"), indent=1)
    json.dump(sealed, open(sealed_path, "w"), indent=1)
    print("wrote public records and sealed held-out stage counts", "(rehearsal)" if rehearsal else ("(coverage)" if study_seed is not None else "(scored)"))


if __name__ == "__main__":
    study = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else None
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--rehearsal" in sys.argv, study)
