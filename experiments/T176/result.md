# T176 · Which clock readings accompany the exported work and calorimeter heat?

On the six-path ramp circuit the home detection fraction remained 0.09269 for all three release instruments. With blind routing the work- and heat-conditioned dimer readings agreed, both −0.05106 − 0.23722i. The Z-sensitive release changed these to **−0.69410 − 0.17099i** for exported work and **+0.63730 − 0.18304i** for heat. Their original-launch masses were 0.04313 and 0.04029, with the remaining 0.00927 retained in the latch. The apparatus therefore resolves a difference in clock ensembles even with identical total detection and paid energy. A blind independent choice of release channel fails that comparison.

Using X instead of Z yielded −0.03817 − 0.17732i and −0.03795 − 0.17631i in those channels. Across eight home/side graph/fixture tests per preparation, none excluded the common-phase criteria under blind routing. Four excluded them under each material-sensitive coupling. The reset instruments act on the dimer after capture. Their selection and back-action affect these readings.

## Calibration and local validation

The selected sine counts (plus/minus) were 206,819/168,379 at Q=5, 93,311/282,131 at Q=6 and 134,307/241,212 at Q=9. The corresponding cosine counts were 986/373,517, 25,646/349,549 and 7,811/367,303. Each analyzer included all 750,000 launches, with the other flux sectors retained. The original Q=2 calibration and lower bank excitation, junction and flux settings are archived. All five B60 instruments share the same counts.

The estimated high-bank step is **0.628840 ± 0.001722 rad** and the high-bank slope **−0.0795830 ± 0.0006607 rad per Q unit**. Here one Q is half an energy gap; both uncertainties are sampling standard errors. Curve fitting fixes the slope only modulo 2π/3, since the two high-bank observations are three Q apart. The quoted value uses the registered principal branch. Integer multiples of 2π/3 are other global slopes capable of changing the Q=8 prediction while preserving the training quadratures. A localized resonance of 0.57 rad at Q=8 is a separate untrained response within the principal slope branch. Absolute action would require a physical reference for ℏ.

Numerical commit `e52e5b7` froze both the Q=8 local prediction and the braided networks. The extra short-loop run was subsequently scored in two independent simulated fixtures without refitting. Each correct full model passed 12/12 absolute port/flux bins; substituting the other full model passed 8/12. The largest lower bound from the two exact Q=8 distributions is 0.055811 per original launch, attained on the selected sine channel. These common short observations are replicated across the five archives and count as one cross-instrument validation.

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
| ramp | low_only | 110/126 | 0.023149 |
| ramp | step_only | 117/126 | 0.020383 |
| ramp | ramp | 126/126 | 0.002694 |
| ramp | resonant | 126/126 | 0.004975 |
| resonant | low_only | 109/126 | 0.023046 |
| resonant | step_only | 117/126 | 0.017346 |
| resonant | ramp | 126/126 | 0.004026 |
| resonant | resonant | 126/126 | 0.002708 |

The largest measured two-world circuit floor is 0.001882 for `heat_exchange` in the four_paths / dimer_X setting. The floor is half the exact separation and is zero when the scenarios produce identical records. Both fully specified laws pass every circuit row at the registered tolerance even when scored in the other fixture. The short validation resolves a response that these particular long-circuit readouts scarcely retain.

The largest calibration-only RMS variation among the preregistered reference readings was 0.003476. The independent bond-by-bond and history-amplitude evaluations differed by at most 6.21e-16 at the generating coordinates. Original-launch probability, finite charge, energy and incident−click−miss accounts met their registered tolerances. On both graphs reversible rod placement takes one bond to the selected B site; directed propagation takes two. The first physical detector contact requires three bonds and a missed contact can add two more. Circuit wiring and synchronized propagation are inputs.

[New short population counts](bank-scan.csv) · [Withheld fourth-balance outcomes](short-held.csv) · [All circuit scores](scores.csv) · [Terminal and heat-cell records](fine.csv.gz) · [Detector encounter records](visits.csv.gz) · [Independent checks](checks.csv) · [Assumed laws](protocol.md) · [Figure](figure.svg)
