# G238 · A finite work receiver and a separately read four-cell calorimeter

In the six-path ramp fixture a funded click population of 0.10166 gave work export 0.07116 gap, heat crossing the calorimeter boundary 0.02033 gap and retained latch energy 0.01017 gap per original launch. Reversing the switch proportions gave 0.02033 work and 0.07116 heat, with the same home capture, retained energy and total export. The bank supplied 0.58170 gap; the field gained 0.48004 gap. The remaining bank supply is accounted for by the three reset channels. A lean bank raised blocked mass from 0.02699 to 0.37132 and lowered home capture to 0.03607.

Every terminal row balances its final field, bank, exported work, heat and retained latch against its initial total. The Z3 counterexample query for an allowed charge transfer and one of the six distinct reset records (one work, four calorimeter cells, one retained) returned `unsat`. The model offers a reversible energy swap to the work weight and an explicitly incoherent calorimeter channel. Its assignment of work and heat relies on those physical receiver models. It does not calculate universal entropy production from the deposited energy.

The sharp-bank controls gave the same registered readings in both cyclic-phase worlds at the archived precision. All four candidate laws also passed all G238 circuit rows at 0.01. Conservation checks validate the ledger but these measurements do not establish the detailed bank-phase law.

## Calibration and local validation

The selected sine counts (plus/minus) were 206,819/168,379 at Q=5, 93,311/282,131 at Q=6 and 134,307/241,212 at Q=9. The corresponding cosine counts were 986/373,517, 25,646/349,549 and 7,811/367,303. Each analyzer included all 750,000 launches, with the other flux sectors retained. The original Q=2 calibration and lower bank excitation, junction and flux settings are archived. All five B60 instruments share the same counts.

The estimated high-bank step is **0.628840 ± 0.001722 rad** and the high-bank slope **−0.0795830 ± 0.0006607 rad per Q unit**. Here one Q is half an energy gap; both uncertainties are sampling standard errors. Curve fitting fixes the slope only modulo 2π/3, since the two high-bank observations are three Q apart. The quoted value uses the registered principal branch. Integer multiples of 2π/3 are other global slopes capable of changing the Q=8 prediction while preserving the training quadratures. A localized resonance of 0.57 rad at Q=8 is a separate untrained response within the principal slope branch. Absolute action would require a physical reference for ℏ.

Numerical commit `704eadd` froze both the Q=8 local prediction and the braided networks. The extra short-loop run was subsequently scored in two independent simulated fixtures without refitting. Each correct full model passed 12/12 absolute port/flux bins; substituting the other full model passed 8/12. The largest lower bound from the two exact Q=8 distributions is 0.055811 per original launch, attained on the selected sine channel. These common short observations are replicated across the five archives and count as one cross-instrument validation.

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
| ramp | low_only | 108/108 | 0.003110 |
| ramp | step_only | 108/108 | 0.002570 |
| ramp | ramp | 108/108 | 0.000512 |
| ramp | resonant | 108/108 | 0.000512 |
| resonant | low_only | 108/108 | 0.003110 |
| resonant | step_only | 108/108 | 0.002570 |
| resonant | ramp | 108/108 | 0.000512 |
| resonant | resonant | 108/108 | 0.000512 |

The largest measured two-world circuit floor is 0.000000 for `blocked` in the four_paths / work_out setting. The floor is half the exact separation and is zero when the scenarios produce identical records. Both fully specified laws pass every circuit row at the registered tolerance even when scored in the other fixture. The short validation resolves a response that these particular long-circuit readouts scarcely retain.

The largest calibration-only RMS variation among the preregistered reference readings was 0.000788. The independent bond-by-bond and history-amplitude evaluations differed by at most 3.55e-15 at the generating coordinates. Original-launch probability, finite charge, energy and incident−click−miss accounts met their registered tolerances. On both graphs reversible rod placement takes one bond to the selected B site; directed propagation takes two. The first physical detector contact requires three bonds and a missed contact can add two more. Circuit wiring and synchronized propagation are inputs.

[New short population counts](bank-scan.csv) · [Withheld fourth-balance outcomes](short-held.csv) · [All circuit scores](scores.csv) · [Terminal and heat-cell records](fine.csv.gz) · [Detector encounter records](visits.csv.gz) · [Independent checks](checks.csv) · [Assumed laws](protocol.md) · [Figure](figure.svg)
