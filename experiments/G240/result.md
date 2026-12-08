# G240 · Two-flavour accepted and absorbed populations after a crossed-path medium

On the six-path ramp circuit, the home-converted mass and conditional fraction were 0.01412 and 0.19356 in matter, versus 0.02975 and 0.40228 in vacuum. The home yields were 0.07293 and 0.07395. Matter’s ±X loss records contained 0.05798 and 0.10280 per original launch, and another 0.04637 were blocked by the electric bank. Vacuum gave 0.05553 and 0.11083 lost, with 0.04617 blocked. The absolute denominators retain failed detection and distinguish conversion from survival.

All opposing full-law forecasts passed the circuit criterion despite the clear fourth-balance short-loop difference. The propagation, attenuation and supplied flavour basis determine the instrument’s sensitivity. This is an effective two-flavour experiment without an absolute weak-interaction calibration.

## Calibration and local validation

The selected sine counts (plus/minus) were 206,819/168,379 at Q=5, 93,311/282,131 at Q=6 and 134,307/241,212 at Q=9. The corresponding cosine counts were 986/373,517, 25,646/349,549 and 7,811/367,303. Each analyzer included all 750,000 launches, with the other flux sectors retained. The original Q=2 calibration and lower bank excitation, junction and flux settings are archived. All five B60 instruments share the same counts.

The estimated high-bank step is **0.628840 ± 0.001722 rad** and the high-bank slope **−0.0795830 ± 0.0006607 rad per Q unit**. Here one Q is half an energy gap; both uncertainties are sampling standard errors. Curve fitting fixes the slope only modulo 2π/3, since the two high-bank observations are three Q apart. The quoted value uses the registered principal branch. Integer multiples of 2π/3 are other global slopes capable of changing the Q=8 prediction while preserving the training quadratures. A localized resonance of 0.57 rad at Q=8 is a separate untrained response within the principal slope branch. Absolute action would require a physical reference for ℏ.

Numerical commit `214e34e` froze both the Q=8 local prediction and the braided networks. The extra short-loop run was subsequently scored in two independent simulated fixtures without refitting. Each correct full model passed 12/12 absolute port/flux bins; substituting the other full model passed 8/12. The largest lower bound from the two exact Q=8 distributions is 0.055811 per original launch, attained on the selected sine channel. These common short observations are replicated across the five archives and count as one cross-instrument validation.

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
| ramp | low_only | 59/60 | 0.014128 |
| ramp | step_only | 60/60 | 0.004531 |
| ramp | ramp | 60/60 | 0.000507 |
| ramp | resonant | 60/60 | 0.002234 |
| resonant | low_only | 57/60 | 0.016504 |
| resonant | step_only | 60/60 | 0.002278 |
| resonant | ramp | 60/60 | 0.002514 |
| resonant | resonant | 60/60 | 0.000506 |

The largest measured two-world circuit floor is 0.001188 for `incident_visits` in the four_paths / vacuum setting. The floor is half the exact separation and is zero when the scenarios produce identical records. Both fully specified laws pass every circuit row at the registered tolerance even when scored in the other fixture. The short validation resolves a response that these particular long-circuit readouts scarcely retain.

The largest calibration-only RMS variation among the preregistered reference readings was 0.000610. The independent bond-by-bond and history-amplitude evaluations differed by at most 3.61e-16 at the generating coordinates. Original-launch probability, finite charge, energy and incident−click−miss accounts met their registered tolerances. On both graphs reversible rod placement takes one bond to the selected B site; directed propagation takes two. The first physical detector contact requires three bonds and a missed contact can add two more. Circuit wiring and synchronized propagation are inputs.

[New short population counts](bank-scan.csv) · [Withheld fourth-balance outcomes](short-held.csv) · [All circuit scores](scores.csv) · [Terminal and heat-cell records](fine.csv.gz) · [Detector encounter records](visits.csv.gz) · [Independent checks](checks.csv) · [Assumed laws](protocol.md) · [Figure](figure.svg)
