"""Agent B · PROBE-0004 · sealed generator and apparatus: hidden launches, fills, calibration errors, stage.

Usage: python3 make_launches.py DESIGN.json PUBLIC_INPUTS.json SEALED.json [--rehearsal | --seed N]

Shuttle: Agent A's T571 interface.  M = c = F = 1, launch momentum K = 0.15 + 1.15 (P + R) for the no-pulse
and single-pulse classes, turning displacement x = sqrt(1 + K^2) - 1, outward positive from the home fiducial.
Double pulse: K = 0.15 + 2.30 g.  Half of the benches of each family have g = 1 (additive drive); the others
have g drawn uniformly in [0.94, 0.995] (the drive compresses under two simultaneous commands).  Which
benches compress is hidden.  Drag of the medium on the shuttle is not modelled.

Ranging: three colours through an ideal two-component mixture with hidden fraction f per launch.  The
differential half-transit between the home reading and the turning reading is x ((1 - f) N_k1 + f N_k2) plus
timing noise, i.e. a two-layer stack with equivalent thicknesses ((1 - f) x, f x): the structure of G640.
Index rows and families W, I, Z are G640's; calibration errors are drawn once per bench.

Stage: Agent B's stage with hidden pitch (nominal 0.00031 of its own old unit, here an unknown multiple of
the T571 unit), hidden orientation and hidden zero.  A read is zero + rint(sub-count offset + sign x / pitch
+ read noise).  The transfer calibration is one read of each T571 fiducial.
"""
import json
import secrets
import sys
import numpy as np

TRUE_ROWS = {"red": [1.25, 1.50], "blue": [1.50, 1.80]}
THIRD = {"W": [1.45, 1.30], "I": [1.80, 2.16 * 1.007], "Z": [1.80, 2.16]}
CAMERA_MARKS_PER_UNIT = 2048


def turn(k):
    return float(np.sqrt(1.0 + k * k) - 1.0)


def main(design_path, public_path, sealed_path, rehearsal, study_seed=None):
    design = json.load(open(design_path))
    seed = 20261212 if rehearsal else secrets.randbits(120)
    salt = "public-rehearsal" if rehearsal else secrets.token_hex(32)
    if study_seed is not None:
        seed, salt = study_seed, "coverage-study"
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(4,))))
    cal, tim, st, sh = design["calibration"], design["timing"], design["stage"], design["shuttle"]
    pitch = st["nominal_pitch"] * rng.uniform(0.97, 1.03)
    sign = int(rng.choice([-1, 1]))
    zero = int(rng.integers(2000, 9000))
    offset = float(rng.uniform(-0.5, 0.5))

    def read(x):
        return zero + int(np.rint(offset + sign * x / pitch + st["read_noise_counts"] * rng.standard_normal()))

    base, pulse = sh["base_impulse"], sh["pulse_impulse"]
    public = {"lane": "PROBE-0004", "agent": "B", "kind": "optical records, launch records and stage transfer calibration; simulated; turning-point stage counts sealed",
              "colours": ["red", "blue", "third"], "components": ["first", "second"],
              "stage_transfer": {"home_fiducial_count": read(0.0), "unit_fiducial_count": read(1.0),
                                 "note": "one read each of the T571 home fiducial (0) and the fiducial one unit outward"},
              "commissioning": {}, "families": {}}
    for name, (p, r) in (("no_pulse", (0, 0)), ("port_pulse", (1, 0)), ("recoil_pulse", (0, 1))):
        x = turn(base + pulse * (p + r))
        public["commissioning"][name] = {"records": [p, r], "stage_count": read(x), "camera_mark": int(np.rint(x * CAMERA_MARKS_PER_UNIT)),
                                         "camera_marks_per_unit": CAMERA_MARKS_PER_UNIT}
    sealed = {"lane": "PROBE-0004", "agent": "B", "rehearsal": rehearsal, "seed": str(seed), "salt": salt,
              "stage": {"pitch": pitch, "sign": sign, "zero": zero, "sub_count_offset": offset}, "families": {}}
    nb = design["benches_per_family"]
    cls = design["classes_per_bench"]
    for fam in design["families"]:
        truth = np.array([TRUE_ROWS["red"], TRUE_ROWS["blue"], THIRD[fam]])
        public["families"][fam] = {}
        sealed["families"][fam] = {"true_group_index": truth.tolist(), "benches": {}}
        compressed = np.zeros(nb, dtype=bool)
        compressed[rng.permutation(nb)[: nb // 2]] = True
        for b in range(nb):
            bench = "%s%d" % (fam, b + 1)
            g = float(rng.uniform(0.94, 0.995)) if compressed[b] else 1.0
            common = cal["common_mode_relative_sd"] * rng.standard_normal(2)
            indep = cal["independent_relative_sd"] * rng.standard_normal((3, 2))
            calibrated = truth * (1 + common[None, :] + indep)
            records = [(0, 0)] * cls["00"] + [((1, 0) if rng.random() < 0.5 else (0, 1)) for _ in range(cls["single"])] + [(1, 1)] * cls["11"]
            records = [records[i] for i in rng.permutation(len(records))]
            xs = np.array([turn(base + 2 * pulse * g) if rec == (1, 1) else turn(base + pulse * sum(rec)) for rec in records])
            f = rng.uniform(*design["medium"]["fraction_range"], len(records))
            stacks = np.stack([(1 - f) * xs, f * xs], axis=1)
            readings = stacks @ truth.T + tim["half_transit_sd"] * rng.standard_normal((len(records), 3))
            counts = [read(x) for x in xs]
            labels = ["%s-%02d" % (bench, i + 1) for i in range(len(records))]
            public["families"][fam][bench] = {"calibrated_group_index": calibrated.tolist(),
                                              "half_transits": {lab: readings[i].tolist() for i, lab in enumerate(labels)},
                                              "records": {lab: list(records[i]) for i, lab in enumerate(labels)}}
            sealed["families"][fam]["benches"][bench] = {
                "double_pulse_gain": g, "calibration_error_common": common.tolist(), "calibration_error_independent": indep.tolist(),
                "turn": {lab: float(xs[i]) for i, lab in enumerate(labels)}, "fraction": {lab: float(f[i]) for i, lab in enumerate(labels)},
                "stage_counts": {lab: int(counts[i]) for i, lab in enumerate(labels)}}
    json.dump(public, open(public_path, "w"), indent=1)
    json.dump(sealed, open(sealed_path, "w"), indent=1)
    print("wrote public records and sealed stage counts", "(rehearsal)" if rehearsal else ("(coverage)" if study_seed is not None else "(scored)"))


if __name__ == "__main__":
    study = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else None
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--rehearsal" in sys.argv, study)
