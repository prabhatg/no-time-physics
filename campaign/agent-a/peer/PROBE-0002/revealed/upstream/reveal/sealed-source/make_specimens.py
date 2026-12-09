"""Agent B · PROBE-0002 · sealed generator: hidden stacks, calibration errors, stage counts.

Usage: python3 make_specimens.py DESIGN.json PUBLIC_INPUTS.json SEALED.json [--rehearsal]

Truth (bench units of G597: half-transit u = group index x thickness, c = 1):
  two materials, three colours.  Red and blue rows are G597's: (1.25, 1.50) and (1.50, 1.80),
  exactly proportional with ratio 1.2.  The third row is the family:
    W  (1.45, 1.30)                 strongly non-proportional third line (the B217 audit's proposal)
    I  (1.80, 2.16 * (1 + 0.007))   normal-dispersion colour, 0.7 % departure from proportionality
    Z  (1.80, 2.16)                 two-term dispersion: every colour stays proportional
Each family has several benches; a bench is one calibration campaign with its own error draw.
Public inputs carry the CALIBRATED matrix (truth times 1 + common-mode + independent errors),
three noisy half-transits per specimen and the stage calibration.  Stage counts are sealed.
"""
import json
import secrets
import sys
import numpy as np

TRUE_ROWS = {"red": [1.25, 1.50], "blue": [1.50, 1.80]}
THIRD = {"W": [1.45, 1.30], "I": [1.80, 2.16 * 1.007], "Z": [1.80, 2.16]}


def main(design_path, public_path, sealed_path, rehearsal, study_seed=None):
    design = json.load(open(design_path))
    seed = 20261210 if rehearsal else secrets.randbits(120)
    salt = "public-rehearsal" if rehearsal else secrets.token_hex(32)
    if study_seed is not None:
        seed, salt = study_seed, "coverage-study"
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(2,))))
    cal, tim, stage = design["calibration"], design["timing"], design["stage"]
    public = {"lane": "PROBE-0002", "agent": "B", "kind": "optical records and calibrations; simulated; stage counts sealed",
              "colours": ["red", "blue", "third"], "materials": ["first", "second"], "families": {}}
    sealed = {"lane": "PROBE-0002", "agent": "B", "rehearsal": rehearsal, "seed": str(seed), "salt": salt, "families": {}}
    for fam in design["families"]:
        truth = np.array([TRUE_ROWS["red"], TRUE_ROWS["blue"], THIRD[fam]])
        public["families"][fam] = {}
        sealed["families"][fam] = {"true_group_index": truth.tolist(), "benches": {}}
        for b in range(design["benches_per_family"]):
            bench = "%s%d" % (fam, b + 1)
            common = cal["common_mode_relative_sd"] * rng.standard_normal(2)
            indep = cal["independent_relative_sd"] * rng.standard_normal((3, 2))
            calibrated = truth * (1 + common[None, :] + indep)
            stacks, pair_of = [], []
            for p in range(design["pairs_per_bench"]):
                l1, l2 = rng.uniform(0.5, 1.0), rng.uniform(0.7, 1.2)
                gamma = rng.uniform(0.6, 1.0)
                stacks += [[l1, l2], [l1 + 0.6 * gamma, l2 - 0.5 * gamma]]
                pair_of += [p, p]
            order = rng.permutation(len(stacks))
            stacks = np.array(stacks)[order]
            pair_of = np.array(pair_of)[order]
            readings = stacks @ truth.T + tim["half_transit_sd"] * rng.standard_normal((len(stacks), 3))
            counts = stage["zero_count"] + np.rint(stacks.sum(axis=1) / stage["pitch"]).astype(int)
            labels = ["%s-%02d" % (bench, i + 1) for i in range(len(stacks))]
            public["families"][fam][bench] = {"calibrated_group_index": calibrated.tolist(),
                                              "half_transits": {lab: readings[i].tolist() for i, lab in enumerate(labels)}}
            sealed["families"][fam]["benches"][bench] = {
                "calibration_error_common": common.tolist(), "calibration_error_independent": indep.tolist(),
                "thickness": {lab: stacks[i].tolist() for i, lab in enumerate(labels)},
                "pair": {lab: int(pair_of[i]) for i, lab in enumerate(labels)},
                "stage_counts": {lab: int(counts[i]) for i, lab in enumerate(labels)}}
    json.dump(public, open(public_path, "w"), indent=1)
    json.dump(sealed, open(sealed_path, "w"), indent=1)
    print("wrote public optical records and sealed stage counts", "(rehearsal)" if rehearsal else "(scored)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--rehearsal" in sys.argv)
