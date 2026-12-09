# Theory after B153

For seven unloaded thermal contacts, **0.262940782** of the synthetic ensembles had no switch. The rival drew a fresh barrier at each contact and predicted **0.127880964**. Both models give **0.760574638** on the single-contact control. After repeated drives, retaining the mobility label in the model predicted the Ramsey fringe and the independently read material endpoint.

| Experiment | Held-out case with largest rival error | Independent reading | Rival − reading | Unit |
|---|---|---:|---:|---|
| [T408 · A silent contact clock with persistent pinning](../experiments/T408/result.md) | thermal-jitter | 0.262940782 | -0.135059817 | probability |
| [T409 · Ramsey phase with fixed or renewed kinetic disorder](../experiments/T409/result.md) | neighbor-revisit | 0.13588957 | +0.0149833405 | contrast |
| [G470 · Residual span of a kinetically mixed material](../experiments/G470/result.md) | neighbor-revisit | 4.32484911 | +0.0186694622 | mark units |
| [G471 · Exhaustion of a finite material recorder](../experiments/G471/result.md) | thermal-jitter | 0.503595628 | +0.0799201313 | probability |
| [G472 · Two or more rearrangements and a surviving interface](../experiments/G472/result.md) | thermal-jitter | 0.412514662 | +0.0698832396 | joint probability |

## Test and limitations

For two contacts at the same site and force, condition on one initial microstate. If an allowed contact flips with probability q and the two tagged mobilities are a and b, fixed mobility raises the probability of silence by q²(a−b)²/4. Z3 4.13.3 certified the polynomial identity and strict positivity under the supplied constraints. The individual no-switch histories have identical observables under either law; the ensemble frequencies differentiate them. The solver did not establish which model describes real matter.

The model supplies a four-cell open chain, length and force units, elastic compliances, an effective two-state Hamiltonian, heat-bath temperature, a synchronization gate and an energy-to-phase calibration. The independent tip carries its own length scale. The instrument calibrations do not derive ℏ, light speed, gravity, fundamental time or an absolute length. All measurements are calculated synthetic populations. No laboratory uncertainty is claimed.

## Theory change

An untagged mean opening probability omits a material memory needed for both clock and return-span prediction. Under unloaded thermal jitter the static span remained degenerate while the finite recorder exhausted on 0.503595628 of all histories. A pulsed neighbor-revisit sequence resolved the same competitors with endpoints 4.324849114 and 4.343518576.

## Falsifier and next comparison

A repeated-contact no-switch excess with the opposite sign would falsify this two-type, fixed-mobility explanation. A decisive continuation would switch a known fraction of labels between contacts, freeze the one-contact transition and test whether the inferred persistence from silent clocks predicts the fringe and tip on a new pulse word.

[Trace the results to protocols, scores and original archives](B153.md) · [Previous theory checkpoint](theory-after-B152.md)
