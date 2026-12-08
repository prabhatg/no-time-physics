# G239 · Colour singlet convergence after alternating noncommuting middle links

On the six-path ramp circuit, the active noncommuting colour transport returned singlet mass 0.01182 per launch; keeping the impurity and using only X rotations gave 0.02692. Their home yields both equalled 0.09145 at the reported precision. The returned impurity-flip mass was 0.00669 with either interaction and zero when the local exchange was bypassed. Thus an absolute singlet measurement can distinguish the rotation-order control at 0.01 even where the home population does not.

The largest two-world floor after calibration is only about 0.00150 in these colour and acceptance readings. All opposing full-law forecasts passed the 0.01 circuit criterion. The local bank test is more discriminating than these colour outputs for the specified extra cyclic phase. SU(2) transport, finite impurity exchange and prepared spin reference remain supplied.

## Calibration and local validation

The selected sine counts (plus/minus) were 206,819/168,379 at Q=5, 93,311/282,131 at Q=6 and 134,307/241,212 at Q=9. The corresponding cosine counts were 986/373,517, 25,646/349,549 and 7,811/367,303. Each analyzer included all 750,000 launches, with the other flux sectors retained. The original Q=2 calibration and lower bank excitation, junction and flux settings are archived. All five B60 instruments share the same counts.

The estimated high-bank step is **0.628840 ± 0.001722 rad** and the high-bank slope **−0.0795830 ± 0.0006607 rad per Q unit**. Here one Q is half an energy gap; both uncertainties are sampling standard errors. Curve fitting fixes the slope only modulo 2π/3, since the two high-bank observations are three Q apart. The quoted value uses the registered principal branch. Integer multiples of 2π/3 are other global slopes capable of changing the Q=8 prediction while preserving the training quadratures. A localized resonance of 0.57 rad at Q=8 is a separate untrained response within the principal slope branch. Absolute action would require a physical reference for ℏ.

Numerical commit `6cca299` froze both the Q=8 local prediction and the braided networks. The extra short-loop run was subsequently scored in two independent simulated fixtures without refitting. Each correct full model passed 12/12 absolute port/flux bins; substituting the other full model passed 8/12. The largest lower bound from the two exact Q=8 distributions is 0.055811 per original launch, attained on the selected sine channel. These common short observations are replicated across the five archives and count as one cross-instrument validation.

| Held fixture | Frozen model | Within 0.01 | Largest absolute error |
|---|---|---:|---:|
| ramp | low_only | 8/12 | 0.115717 |
| ramp | step_only | 8/12 | 0.036189 |
| ramp | ramp | 12/12 | 0.000717 |
| ramp | resonant | 8/12 | 0.111988 |
| resonant | low_only | 8/12 | 0.226947 |
| resonant | step_only | 8/12 | 0.075811 |
| resonant | ramp | 8/12 | 0.111640 |
| resonant | resonant | 12/12 | 0.000856 |

## Network predictions and ambiguity

| Held fixture | Frozen model | Within 0.01 | Largest absolute error |
|---|---|---:|---:|
| ramp | low_only | 67/72 | 0.017893 |
| ramp | step_only | 72/72 | 0.005660 |
| ramp | ramp | 72/72 | 0.000498 |
| ramp | resonant | 72/72 | 0.002761 |
| resonant | low_only | 67/72 | 0.020892 |
| resonant | step_only | 72/72 | 0.003395 |
| resonant | ramp | 72/72 | 0.003233 |
| resonant | resonant | 72/72 | 0.000503 |

The largest measured two-world circuit floor is 0.001499 for `incident_visits` in the four_paths / bypass setting. The floor is half the exact separation and is zero when the scenarios produce identical records. Both fully specified laws pass every circuit row at the registered tolerance even when scored in the other fixture. The short validation resolves a response that these particular long-circuit readouts scarcely retain.

The largest calibration-only RMS variation among the preregistered reference readings was 0.000777. The independent bond-by-bond and history-amplitude evaluations differed by at most 6.66e-16 at the generating coordinates. Original-launch probability, finite charge, energy and incident−click−miss accounts met their registered tolerances. On both graphs reversible rod placement takes one bond to the selected B site; directed propagation takes two. The first physical detector contact requires three bonds and a missed contact can add two more. Circuit wiring and synchronized propagation are inputs.

[New short population counts](bank-scan.csv) · [Withheld fourth-balance outcomes](short-held.csv) · [All circuit scores](scores.csv) · [Terminal and heat-cell records](fine.csv.gz) · [Detector encounter records](visits.csv.gz) · [Independent checks](checks.csv) · [Assumed laws](protocol.md) · [Figure](figure.svg)
