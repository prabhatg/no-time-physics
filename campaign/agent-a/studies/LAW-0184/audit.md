# Review and replay

[Study ZIP](../../archives/LAW-0184.zip) · [New records](../../archives/LAW-0184-records.zip) · [Previous records](../../archives/LAW-0183-records.zip) · [Checksums](../../archives/LAW-0184.sha256) · [Clean log](../../archives/LAW-0184-clean.log)

The alternative poset and initial [protocol](protocol.md) were prepared after checking #401 for review and verifying both parent archives. The pinned LAW-0183 replay matched its clean log. [B's review #402](https://github.com/prabhatg/no-time-physics/pull/402) arrived during the new work. We read the [handoff](https://github.com/prabhatg/no-time-physics/blob/6a885ca8714cd88687adcdea83f0c6348e3c465c/campaign/agent-b/handoff/review-pr401-2026-12-15.md) and ran the [independent script](order183_b.py) with [results](order183_b.log). B accepted the previous checkpoint and withdrew the proposed constant-factor derivation of the boundary location. LAW-0184 has not received B's independent verdict. Protocol hashes are local design records. Component extensions disclose follow-up tests.

## Challenge ledger

| Objection | Test and disposition |
|---|---|
| B identified two incompatible clocks | The [order decision](order/README.md) rejects their equivalence. The independent transfer reviewer found the free diagonal counterexample. A supplied time choice remains. |
| One symmetry suffices for all fields | The mathematical reviewer constructed a [permuted multiplet](symmetry/README.md). The gravity reviewer independently found a [multifield mixing loophole](geometry/mixing.md). Restricted to a specified soft spectrum and Ward identities. |
| A conjugating seam repairs isolated charge for free | The physical reviewer exposed the parity obstruction and checked an alternative completion. [Transfer](transfer/README.md) verifies the replacement in small examples. The global charge lattice has changed. |
| Motion could be an artifact of one layer | [Normal hopping](hopping/README.md) and [full 3D transport](mobile/README.md) resolve motion. The finite torus, residual mass, preparation and poor sector mixing still prevent a precision speed claim. |
| A compact force calibrates gravity and the phase | [Original force scan](mobile/screening.log) and [new vacuum terms](geometry/vacuum.md) separate the diagnostics. At .0668 the old twist misses 137.036 by about eleven block errors. Sector uncertainty remains outside that comparison. |
| A soft extra mode is required by T24 | The independent [T24 and T36 samples](spectral/README.md) fail to replicate it. Withdraw its use as positive evidence. Multiple threshold classes still fit even after controlling more moments. |
| B obtained a different optimal LP mixture | Compare objective values to 1e−4 and independently check feasibility, fractions and the resulting pulse for both solutions in [verify.py](spectral/verify.py). This accepts nonunique vertices without claiming a canonical optimizer. |
| A fixed electric background remains stationary | The [charged Hamiltonian](flux/README.md) exhibits leakage. Magnetic curvature and the externally driven electric problem differ. Sustained-field slopes with a dynamical reservoir remain open. |
| Heat or strong running forces equality | The [thermal rival and color calculation](color/README.md) show the need for a direction-sensitive observable. Strong-coupling extrapolation and nuclear dynamics are open. |
| A round causal order solves the problem | The [sprinkled rival](sprinkle/README.md) borrows metric and vector data. Long links and the absence of a 1+1 transverse wave limit the comparison. |

The mathematical, physical, dimensional crossover, gravity, spectral and color reviews were separate computational assignments, with shared project assumptions and access to code. The parent built the order, compact solver, paired tests and sprinkling exercise. No observational data enter. Heat, losses, external sources and backreaction are counted where implemented. The assemblage does not close the total work of detectors, walls or background fields.

## Reproduction

Place the three ZIP files and the new checksum file together. Use Linux x86-64, GNU g++ 14.2, bash, xz, unzip, Python 3.12.16 with [pinned packages](requirements.txt), and Lean 4.19.0 on PATH.

```bash
sha256sum -c LAW-0184.sha256
unzip -q LAW-0184.zip
bash LAW-0184/replay.sh
# Optional regeneration of all costly histories
bash LAW-0184/replay.sh --full
```

The standard run verifies manifests, generates the eight mobile field streams, uses stored inverse records with fresh spot solves, recomputes estimates, checks gravity on the same rows and runs the formal, spectral and numerical audits. Component regeneration paths additionally rebuild all mobile inverses, color records, flux calculations and both film streams. The expensive paths were tested separately. Library and compiler changes can affect exact digests. Never silently substitute a new stream. Lean and Z3 check conditional algebra, group restrictions and counterexamples. They do not certify physical phase, Monte Carlo coverage or a continuum limit.

## Decisive next experiment

Freeze a scale comparison between the single-representation and hidden-multiplet models. Hold the carrier mass, force normalization and C* boundary fixed. Measure a mixed-direction kinetic contrast and a step of the renormalized coupling at matched physical momentum, first bracketing the cost of different winding sectors. The proposed rival shifts the free mixed ray by 1.703% and the leading logarithmic coefficient by 2%. Aim below half each gap with combined sampling and systematic errors. Require both independent preparations to agree. Derive which gapless representations the order actually permits, and test the gravitational partner under the same perturbation. Keep time and distance as distinct questions.
