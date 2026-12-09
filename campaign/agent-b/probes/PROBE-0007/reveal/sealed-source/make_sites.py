"""Agent B · PROBE-0007 · sealed generator and apparatus: launches, ranging, stage and counter at hidden sites.

Usage: python3 make_sites.py DESIGN.json PUBLIC_INPUTS.json SEALED.json [--rehearsal | --seed N]

Mechanics as in G644 with the relativistic drive at every site: hidden a in [0.8, 1.25]; hidden survey factor
(c = 1 at three of the six sites of a family, otherwise 1 + s u, u in [0.015, 0.06]); K = base + pulse_P P +
pulse_R R with (0.15, 1.15) perturbed by 5 % and 0.05 % shot jitter; x = (c^2/a)(cosh eta - 1), tau = 2 (c/a) eta.
Light: at three of the six sites of a family light travels at the mechanical invariant speed c; at the other
three at c (1 + s u), u in [0.015, 0.06].  The two choices are drawn independently.
Medium: refractivity rows r_k by family W (0.30, 0.60, 0.45), I (0.50, 0.51, 0.505), Z (0.50, 0.50, 0.50);
hidden density f in [0.3, 0.7] per site; round-trip transit of colour k to stage length l is
2 l (1 + f r_k) / c_light, read by the counter (missing with probability 0.02).  The public index table is
1 + r_k times (1 + common-mode + independent errors), one draw per site.
Stage: hidden pitch and orientation, hidden zero per site; target reads are sealed (missing with probability 0.005).
"""
import json
import secrets
import sys
import numpy as np

REFRACTIVITY = {"W": [0.30, 0.60, 0.45], "I": [0.50, 0.51, 0.505], "Z": [0.50, 0.50, 0.50]}


def main(design_path, public_path, sealed_path, rehearsal, study_seed=None):
    design = json.load(open(design_path))
    seed = 20261214 if rehearsal else secrets.randbits(120)
    salt = "public-rehearsal" if rehearsal else secrets.token_hex(32)
    if study_seed is not None:
        seed, salt = study_seed, "coverage-study"
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(7,))))
    st, ct, rg, cal = design["stage"], design["counter"], design["ranging"], design["calibration"]
    pitch = st["nominal_pitch"] * rng.uniform(0.97, 1.03)
    sign = int(rng.choice([-1, 1]))
    rate = ct["nominal_cycles_per_unit"] * rng.uniform(0.97, 1.03)

    def count(tau, miss=0.0):
        if rng.random() < miss:
            return None
        return int(np.rint(rng.uniform(-0.5, 0.5) + rate * tau + ct["read_noise_cycles"] * rng.standard_normal()))

    public = {"lane": "PROBE-0007", "agent": "B", "kind": "launch calibration records, three-colour transit counts, index tables and transfers; simulated; target stage counts sealed",
              "colours": ["red", "blue", "third"], "counter_transfer": {"reference_interval": ct["reference_interval"], "reference_count": count(ct["reference_interval"])}, "families": {}}
    sealed = {"lane": "PROBE-0007", "agent": "B", "rehearsal": rehearsal, "seed": str(seed), "salt": salt, "stage": {"pitch": pitch, "sign": sign},
              "counter": {"cycles_per_unit": rate}, "families": {}}
    ns = design["sites_per_family"]
    for fam in design["families"]:
        public["families"][fam], sealed["families"][fam] = {}, {}
        off_c = np.zeros(ns, dtype=bool); off_c[rng.permutation(ns)[: ns // 2]] = True
        off_light = np.zeros(ns, dtype=bool); off_light[rng.permutation(ns)[: ns // 2]] = True
        for s in range(ns):
            site = "%s%d" % (fam, s + 1)
            a = float(rng.uniform(0.8, 1.25))
            c = float(1 + rng.choice([-1, 1]) * rng.uniform(0.015, 0.06)) if off_c[s] else 1.0
            light_ratio = float(1 + rng.choice([-1, 1]) * rng.uniform(0.015, 0.06)) if off_light[s] else 1.0
            c_light = c * light_ratio
            base, pulse_p, pulse_r = 0.15 * (1 + 0.05 * rng.standard_normal()), 1.15 * (1 + 0.05 * rng.standard_normal()), 1.15 * (1 + 0.05 * rng.standard_normal())
            zero, offset = int(rng.integers(2000, 9000)), float(rng.uniform(-0.5, 0.5))
            f = float(rng.uniform(*rg["density_range"]))
            r = np.array(REFRACTIVITY[fam])
            index_cal = (1 + r) * (1 + cal["common_mode_relative_sd"] * rng.standard_normal() + cal["independent_relative_sd"] * rng.standard_normal(3))

            def read(x, miss=0.0):
                if rng.random() < miss:
                    return None
                return zero + int(np.rint(offset + sign * x / pitch + st["read_noise_counts"] * rng.standard_normal()))

            def transit(length):
                return [count(2 * length * (1 + f * rk) / c_light, rg["missing_probability"]) for rk in r]

            cmds = [(int(k[0]), int(k[1])) for k, n in design["mechanics"]["calibration_commands"].items() for _ in range(n)]
            cmds = [cmds[i] for i in rng.permutation(len(cmds))]
            pub = {"home_fiducial_count": read(0.0), "unit_fiducial_count": read(1.0), "calibrated_index": index_cal.tolist(), "launches": {},
                   "unit_fiducial_transit": [count(2 * 1.0 * (1 + f * rk) / c_light) for rk in r], "targets": {}}
            sec = {"a": a, "c": c, "light_ratio": light_ratio, "c_light": c_light, "density": f, "stage_zero": zero, "stage_offset": offset, "targets": {}}
            for i, (p, q) in enumerate(cmds):
                k = (base + pulse_p * p + pulse_r * q) * (1 + 0.0005 * rng.standard_normal())
                eta = np.arcsinh(k / c)
                pub["launches"]["%s-L%02d" % (site, i + 1)] = {"command": [p, q], "counter": count(2 * c / a * eta, ct["missing_probability"]),
                                                              "stage_count": read(c * c / a * (np.cosh(eta) - 1), st["missing_probability"])}
            for j in range(rg["targets_per_site"]):
                length = float(rng.uniform(*rg["target_span_range"]))
                label = "%s-T%02d" % (site, j + 1)
                pub["targets"][label] = {"transit": transit(length)}
                sec["targets"][label] = {"length": length, "stage_count": read(length, st["missing_probability"])}
            public["families"][fam][site], sealed["families"][fam][site] = pub, sec
    json.dump(public, open(public_path, "w"), indent=1)
    json.dump(sealed, open(sealed_path, "w"), indent=1)
    print("wrote public records and sealed target stage counts", "(rehearsal)" if rehearsal else ("(coverage)" if study_seed is not None else "(scored)"))


if __name__ == "__main__":
    study = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else None
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--rehearsal" in sys.argv, study)
