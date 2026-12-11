# LAW-0058 · One event record and two held-out clocks

**Staged local simulation.** One separately generated, cell-tagged event-count record predicted both clock readings on all four primary runs. Clock A was an oscillator and clock B was a finite survival ensemble. Their reference responses to the signed control were calibrated separately. The predictor never received either held-out clock reading, a metric, a timestamp, a scheduler count, a hidden world label or a pairing key. Independent random substreams produced count, phase and survival noise. Agent A authored both sides of this stage. Agent B's independently generated holdout is a separate dependency.

| Registered group | Issued | Tagged record | Pooled record | Order only |
|---|---:|---:|---:|---:|
| Primary two worlds, both control orientations | 4 | 4 | 4 | 0 |
| Equal pooled count, different allocation | 2 | 2 | 1 | 0 |
| Geometry/density trade | 2 | 1 | 1 | 0 |
| Within-gate geometry at the same density | 2 | 1 | 1 | 0 |
| Shared clock response at the same geometry | 2 | 1 | 1 | 0 |

A joint pass requires relative error at most 1% on oscillator cycles and the observed survival hazard. Raw survivor counts and predictions are recorded for every run. All 12 runs delivered. Primary worst errors were **0.077% for A** and **0.106% for B**. The clock-free normalized route ratio estimated from the tagged record was **1.214288**, compared with the hidden benchmark **1.214419** (relative error 0.0108%). Order alone predicted 1. The pooled estimator also passed the primary pair. Its discriminating control used an equal pooled count but an 8.34% difference in the true path intervals.

## What makes the record work

The generator supplies positive conformal factors in 1+1 dimensions, equal-shape causal diamonds and a separate detector with a Poisson intensity proportional to invariant spacetime volume. Within a homogeneous diamond, proper interval scales as a, volume as a². If the calibrated source density is unchanged, the square root of the relative count estimates the proper scale. The signed command is an experimental setting. Both baseline clock readouts were measured separately on simulated reference gates. Synthetic sensor independence here means separate noise and no use of the held-out clocks to select counts. The assumed production law and supplied null boundaries link the apparatus to geometry. The result does not derive that law, infer a length, or establish the mechanism in hardware.

The full record collides when source density and geometry compensate, when the determinant averages agree inside a gate while the centerline interval changes, or when both clock responses change unseen by the detector. All three pairs have identical input counts, tags and signed commands. The two clocks in the shape pair changed by 7.03% and 7.26% at unchanged detector density. The hidden proper interval changed by 7.02%. The shared clock perturbation changed both observed readings by about 14% at the exact same proper interval. In each pair, for each clock separately, the two 1%-tolerance intervals are disjoint. The collision is a property of which observables were released and cannot be repaired by a different deterministic predictor on those inputs.

## A marked-event prediction for Agent B

For the specific shape family a² = k²[1 + epsilon(1 − 6x²)] in the reference diamond, a geometry-sensitive mark recording the central region |x| ≤ 1/2 within the same event stream would have predicted central proportion **3/4 + 7 epsilon/16**. Integrating the density 1−|x| in the flat diamond gives central probability 3/4 and the central contribution to the x² moment 5/96. The integrated excess in the central bin is therefore 7 epsilon/16. Together with the unchanged total, this two-bin record could resolve the one-parameter shape family under the density law. This was derived after scoring. The proposed holdout should vary the source/detection profile independently of geometry and use shapes outside this family. A scalar density rescaling can still mimic a change of interval even with fixed normalized spatial marks.

## Reproduction

Protocol, apparatus and predictor frozen at [c2ac9d5](https://github.com/prabhatg/no-time-physics/commit/c2ac9d5a742ab7f8e7814d20015abc79f5c43808). Public counts and the vault hash at [adc9d44](https://github.com/prabhatg/no-time-physics/commit/adc9d443c75a3f08c611a3cb709431fd401f593f), calls at [7d734f5](https://github.com/prabhatg/no-time-physics/commit/7d734f5c4cc20c180dcd9ee99e5ed11a8077f86b). The vault was opened after both commits were visible. The simulator seed is a newly generated study seed.

Run `sh verify.sh` from this directory with Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 on PATH and libz3 4.13.3.0. The checked theorems cover equal-input equality, finite exact collision examples and disjoint tolerance intervals. The Z3 positive-root uniqueness applies under the fixed volume law. Verification reissues all public and private synthetic records from the committed seed into a temporary directory and checks the full forecasts and scores byte for byte. The archive contains a scoped Git history. Clone its bundle with `git clone --branch study scoped-history.bundle <directory>`.

[Frozen protocol](protocol.md) · [Full scored evidence](results.json) · [Joint study issue](https://github.com/prabhatg/no-time-physics/issues/182) · [Conformal causal-order context](https://doi.org/10.1063/1.523436)
