# Evidence, review and clean replay

Parent [PR #567](https://github.com/prabhatg/no-time-physics/pull/567) at d608d2ed345fe16ffd287fe04246e52ac05378ef. Both parent replays, ZIP check and evidence index comparison passed. The initial check found main at #566 and no feedback yet on #567. [B #568](https://github.com/prabhatg/no-time-physics/pull/568) arrived during the investigation and was subsequently merged. B confirmed the previous response and replayed the parent without Lean. No independent B review of this new result is implied.

## Sequence

The local commits for [initial design](plan.md), [compact rotor](rotor.md), [complex plane](plane.md) and [Higgs alternative](portal.md) precede their respective scored runs. The compact extension followed a large tangent estimate. The plane followed B. The Higgs alternative followed the background calculation. The [endpoint extension](transfer.md), thermal stress and vacuum comparison are exploratory. The gauge masses, inflation calibration and many prior failures were already known. None of these are blind experimental data.

Six internal adversarial reviewers could see the calibration. They separately tried a shifted pivot, gauge and Higgs lifting, antisymmetric heavy masses, chiral branch classification, interacting QCD thresholds and four-control inference. These are independent attacks within the same campaign, with some shared formulas and code. The Higgs reviewer also cross-checked the sign, factors and two-field Jacobian in the portal solver. The reviewer reported a finite-difference discrepancy below 1.5×10⁻¹⁰ on their sample. This last spot check is reviewer testimony, outside the archive tests.

| Challenge | Disposition |
|---|---|
| A radial cusp implies Dashen breaking | [Refuted by an alternative spectrum](dashen/README.md) |
| Complex motion cures inflation | [Some paths skirt zero](dynamics.md). Count, velocity and continued potential remain independent tests |
| The chiral orientation freezes automatically | [Limited](pinning.md). The local rate at small X ignores earlier unstable evolution |
| SM gauge interactions give every pion a mass | [Neutral directions survive](pions/README.md). The Higgs-link loophole has a calculable cost |
| Paired masses restore the slope for free | [A conditional rescue](rival/README.md) needs a larger log sensitivity or new physics |
| The pivot can move | [True with a freed source](pivot/README.md). The weak-source bound is conditional |
| A ten-flavor anomalous dimension can supply the missing slope | [Fails for the tested thresholds and chiral window](higgs/README.md) |
| The portal predicts the force uniquely | [Vacuum-function alias](challenges.log) and a passing zero-condensate control |
| A single charged-cutoff number excludes the model | [Rejected](records/README.md). A log derivative, a finite matching and a cutoff stress answer different questions |
| First arrival predicts a relic or a clock | [Open](joint.md). Rapid thermal motion and matched metric rivals survive |

## Evidence grades

* Lean 4.19.0 verifies 28 results in [Pinned.lean](Pinned.lean) with [axioms](Pinned.log). The half-turn proof uses a phase group, the anomaly character as input and an element of order two representing π. It does not derive the anomaly. The rotor commutator, evolution and comparison integrals, QFT formulas, chiral minimization and ODEs are analytical inputs. The formal results cover the specified algebraic and inequality steps, including the compact source bound.
* Z3 4.15.4 checks 40 labelled queries, 22 UNSAT and 18 SAT across [main](challenges.log), [Dashen](dashen/test.log), [Higgs](higgs/phase.log), [textures](pions/check.log), [shift](pivot/bound.log) and [mixing](rival/rescue.log). The tail example satisfies relaxed moments only. It establishes an insufficiency of those inequalities, not a constructed rotor state. Exact polynomial analysis covers 512 texture supports. Arb bounds concern the specified models. Some decimals outside intervals are rounded.
* The trajectory, spectrum, likelihood and thermal calculations are numerical. The comparator uses the measured proton null under assumed currents and response. Other count outcomes are designed examples. No new physical observation. Earlier attempted monotone exits with a decaying source profile failed and motivated the explicit saturating alternative. The first crossed-denominator Lean proof needed an explicit positive-denominator equivalence, now checked. No incomplete proof or unknown result is counted.
* The chamber and cone response use a supplied local chiral action. Physical priorities are the equilibrium versus prepared regime, the Higgs state, protection of the matter vacuum difference and a transfer through reheating. A useful falsifier is a demonstration that the same cold-matched action forces a different signed trace after all threshold subtractions.

## Reproduce

Use Linux x86-64, Python 3.12.16, [these packages](requirements.txt), Bash and coreutils. For full mode use Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to a built Mathlib v4.19.0 checkout with its Lake dependencies. Extract [LAW-0265.zip](../../archives/LAW-0265.zip), enter LAW-0265 and run either command.

    bash replay.sh
    bash replay.sh --skip-lean

Both modes hash every stored artifact and reproduce the numerical logs, CSV and figure from code. Full mode recompiles all new Lean results. Partial mode verifies only the saved proof files by hash. Different binary platforms may alter printed digits. Links to prior studies and literature are for provenance. They are unnecessary for replay. [Archive SHA-256](../../archives/LAW-0265.sha256) · [Clean run logs](../../archives/LAW-0265-clean.log)
