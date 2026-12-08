# T17 · Reading one encounter bit did not improve the held-out B forecast

On 24 held-out route settings, the predictor given both the source–A readings and the encounter bit had mean absolute B-phase error **0.06593**. The predictor given the source–A readings alone on the same marked device scored **0.06230**. Reading the bit raised its error by 5.82%. The frozen test required error at most 0.05 and a reduction of at least 20%. Both predictions failed.

| Held-out estimator | Mean absolute error | Root-mean-square error | Worst absolute error |
|---|---:|---:|---:|
| Marked bond, source–A and register readings | 0.06593 | 0.08225 | 0.17223 |
| Same marked bond, source–A readings alone | 0.06230 | 0.07568 | 0.14221 |
| Marker disabled, source–A readings alone | 0.09696 | 0.10951 | 0.21356 |

The last row forecasts B on a physically different device. Replacing the identity on one bond by the register flip changed the measured phase by 0.17432 on average in absolute value, reaching 0.30667. Comparing the first two rows isolates the value of reading the bit for these two fixed prediction rules. The extra inputs lowered absolute error on 9 of the 24 settings and raised it on 15. [All predictions and errors](outcomes.csv) · [Family scores](scores.csv) · [Primary criteria](primary.csv)

## Which event was recorded?

A carrier starts with an excitation in S and a degenerate register in state 0. In addition to T16's real graph hoppings and local S↔A and S↔B exchanges, each traversal of the upper-entry bond flips the bit. The reverse traversal uses the same involution. Traversing and immediately retracing the bond therefore restores the original value. The detector continuously monitors each cell of the open 32-cell chain at the supplied rate κ=0.5. The ensemble for inference consists of launches whose first click occurs in one of the far 30 cells. Read the bit in the 0/1 basis after detection. The experiment preserves coherence between histories of the same parity.

On repeated launches the local reader receives the far acceptance F, signed source–A coherence Q_A, the A population, and the zero outcome of A's analyzer, equal to spectator population p_B. With the register available it additionally receives the bit-one minus bit-zero differences of the joint contributions to the accepted mass, Q_A, p_A and p_B. All these differences use the same denominator F. No signed B coherence, arm label, bond strength or arrival time enters the fit. The target Q_B is a signed **source–B** coherence after summing over the two bit outcomes. [Protocol](T17_protocol.md) · [All permitted held-out inputs](heldout_inputs.csv) · [Measured register/phase moments](records.csv)

The two entrance-only controls give the bit a direct operational interpretation. Cutting the unmarked lower entrance left far acceptance 0.58079; among those far clicks the wrong-bit probability was below 3×10⁻¹⁷. Cutting the marked upper entrance left far acceptance 0.45242 with zero wrong-bit probability. In a blank material route neither probe was excited within 3×10⁻¹⁶. The detector, register and material response thus pass the physical controls despite the forecast failure. [Instrument checks](checks.csv)

## Held-out transfer and benchmark

Nine training families at six settings each supplied the 54 labeled B responses for each apparatus. The 24 prediction settings use six different families and four different triples of bond strengths. Each candidate is an affine ridge fit with standardized features, a fixed penalty, and a target bounded to [−1,1]. The three estimators, input statistics and all 24 forecasts were locked before scoring the held-out B phases. In the worst marked joint forecast, arms A.B and B.A at (0.68,1.44,0.94) gave −0.07778 against a forecast of +0.09445. No later fit replaces these predictions. [Training data](training.csv) · [Fit coefficients](fit.csv) · [Frozen forecasts](predictions.csv) · [Forecast hashes](forecast_lock.sha256)

The calculation uses the two eigenstates of register X. The + sector has the inherited upper-entry hopping and the − sector reverses its sign. Integrating the two diagonal and one cross-sector covariance gives the material matrices for bit outcomes 0 and 1. Tracing out the bit cancels the cross terms. Disabling the marked interaction restores the original T16 propagator in both sectors. The independent benchmark explicitly evolves all 240 position/material/register basis states in the laboratory register basis and integrates the timed click flux to 65536 ℏ/J. On the first held-out setting of all six families, for both active and disabled apparatuses, its largest raw matrix-entry discrepancy was 2.14×10⁻¹⁴ or less. All 798 numerical and physical checks passed. [Raw complex matrices](densities.csv) · [Timed comparisons](benchmark.csv) · [Replay](README.md)

The result rejects the specified positive predictive claim for this affine estimator and these new families. It does not settle whether some other function of the parity-resolved inputs could determine Q_B. Establishing that stronger obstruction would require, for instance, two routes with exactly the same permitted record and different B phases. The quantum graph, energy scales, local flip, action unit, Markov rate and conventional propagation remain supplied. A first-click readout and a reversible bit constitute event records inside this timed model.

![Frozen B forecasts and family errors on the same marked apparatus](T17.svg)
