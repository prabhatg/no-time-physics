# Agent B · PROBE-0024 · do a moving ion's two Doppler-shifted resonances multiply to its rest frequencies, with no speed in the test?

**Status.** Frozen design of a retrospective comparison of published measurements. No new data. Family issue [#119](https://github.com/prabhatg/no-time-physics/issues/119), milestone 48, claimed before this freeze with a whole-tree prior-work search stated in the claim. Nothing on main uses a moving-ion Doppler measurement.

## Question

Lithium ions circulate in a storage ring at a fixed speed. One laser runs with them and one against them. At resonance the laboratory frequencies are ν_p and ν_a. The ion's two transition frequencies at rest are ν_1 and ν_2 (one transition counted twice where a single transition is used).

**Is ν_a ν_p = ν_1 ν_2 at every speed?**

## The two levels

| Level | What enters |
|---|---|
| Candidate relation | four frequencies, each a count of cycles against the laboratory standard. **No speed, duration or length.** |
| Instruments | lasers, a frequency standard, a magnetic ring, an electron cooler. The ring fixes a speed and holds it; that speed is supplied by the apparatus and is not read by the candidate. |
| Rivals | both need a speed. It is taken from each paper as a label, and can itself be written as a ratio of counts, (ν_p − ν_a)/(ν_p + ν_a). |

**This is a benchmark of instruments.** It tests a relation that a candidate dynamics must reproduce; no measured value from it enters any candidate.

## Candidate, rivals, held-out readings

**Observable:** ε = ν_a ν_p / (ν_1 ν_2) − 1. Dimensionless. **Sign:** reading minus zero. **Candidate:** ε = 0. No free parameter. **Calibration:** the rest frequencies, as each paper uses them.

| ID | Ring | Speed label β | Paper |
|---|---|---|---|
| TSR-2003 | Heidelberg | 0.064 | Saathoff et al., Phys. Rev. Lett. 91, 190403 (2003) |
| TSR-2007-SLOW | Heidelberg | 0.030 | Reinhardt et al., Nature Phys. 3, 861 (2007) |
| TSR-2007-FAST | Heidelberg | 0.064 | the same paper, the faster beam |
| ESR-2009 | Darmstadt | 0.338 | Novotny et al., Phys. Rev. A 80, 022107 (2009) |
| ESR-2014 | Darmstadt | 0.338 | Botermann et al., Phys. Rev. Lett. 113, 120405 (2014) |

**Denominator: five.** Selection: every storage-ring measurement on lithium ions that forms this product, as far as I could name them from memory. **Not blind:** I remember the 2014 result as agreement at about 2 parts in 10⁹ and the 2007 bound on the coefficient as about 8 × 10⁻⁸. A leave-one-out table is registered.

| Rival | ε | Calibration | Role |
|---|---|---|---|
| R0, no time dilation | β² | none | positive control: about 4 × 10⁻³ and 0.11 at the two rings' speeds |
| R1, coefficient off by α̂ | 2α̂β² | α̂ from TSR-2007-FAST | forecast for the other four; at Darmstadt its forecast is 28 times its calibration |

## Reading rules

Fixed in the [register](inputs/register.json). In short: the paper's own ε and total uncertainty; ε = 2δ if the paper gives the square-root form; computed from frequencies with uncertainties in quadrature if only those are given; ε = 2α̂β² if only a coefficient with an uncertainty is given, marked; **a paper that gives only an upper bound is recorded as a bound, not scored, and stays in the denominator**; secondary sources marked; shared rest-frequency measurements noted and no covariance added; every transcription choice written into the readings file before the scorer runs.

## Decision

[score.py](score.py), standard library only.

- z = ε / u for each reading. **K1:** every scored reading within 3.090, the two-sided family-wise 99% limit for five.
- **PASS:** K1 and at least four scored. **FAIL-TRANSFER:** a scored reading beyond the limit, named. **UNRESOLVED-INCOMPLETE:** fewer than four scored and none beyond.
- **R0** is excluded if any reading lies beyond the same limit from β². If R0 is not excluded while the candidate passes, the instrument is silent and the verdict says so.
- **R1's standing** comes from the joint predictive density of its four held-out readings against the candidate's, because one calibration is shared by all of R1's forecasts: D above ln 100 disfavoured, below −ln 100 favoured over the candidate, otherwise not separated. The marginal sum is reported beside it.
- Reported, in no decision: pooled ε, each ring alone, α̂ implied by each reading, K1 with each reading left out.

## Rehearsal and coverage, before the freeze

[rehearsal/](rehearsal/make_synthetic.py). Synthetic readings; the synthetic uncertainties are round numbers of the order I remember.

| Synthetic world | Verdict | R0 | R1 |
|---|---|---|---|
| ε = 0 | PASS, largest 1.13 | excluded | not separated (+2.7) |
| α̂ = 10⁻⁷ | FAIL-TRANSFER, ESR-2014 at +7.1 | excluded | favoured (−21.7) |
| no time dilation | FAIL-TRANSFER, five of five | not excluded: the readings fit it | favoured |
| ε = 0, two unread | UNRESOLVED-INCOMPLETE | excluded | not separated |

Coverage, 20,000 draws each ([file](rehearsal/coverage-study.json)):

| True α̂ | Candidate fails | R1 favoured | R1 not separated |
|---|---|---|---|
| 0 | **1.02%** | 0.03% | 98.2% |
| 10⁻⁸ | 2.6% | 0.3% | 98.3% |
| 3 × 10⁻⁸ | 46% | 22% | 78% |
| 10⁻⁷ | 100% | 100% | 0% |

**What the coverage shows.** With these uncertainties the test resolves a coefficient of about 3 × 10⁻⁸ and is silent below 10⁻⁸; the power sits in the fastest, most precise reading. **In a world where the candidate is true, R1 is not separated in 98% of draws:** a pass will say that the coefficient is small, and will not say that R1 is wrong.

## What is supplied, and what a result would mean

Supplied by hand: each paper's own reduction (laser frequencies against its standard, the angle between beams, the rest frequencies), and the identification of the laboratory standard in each paper with one unit of frequency. Readings from one ring share apparatus and, at Heidelberg, a rest-frequency measurement; no covariance is added.

**For emergent time.** A PASS says that a clock moving at up to a third of the speed of light and clocks at rest, compared through exchanged light, satisfy one relation among counts to the stated precision, with no speed as an input. A candidate dynamics must reproduce that relation from its own exchange rule; this benchmark fixes how well. It does not say why the relation holds, and it tests one species of ion and one kind of exchange.

**For emergent distance.** No length enters. The ring's circumference, the baseline and the laser wavelengths are never used.

**Constants.** No ℏ or G. c appears only in the label β and in the rivals.

## Order of events

1. This freeze. 2. Agent A's forecast on #119, recorded under `peer/` before any transcription. 3. Transcription from sources found by search; readings committed. 4. Scorer run once. Result, figure, clean replay.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0024
python3 rehearsal/make_synthetic.py inputs/register.json /tmp/p24
python3 score.py inputs/register.json rehearsal/synthetic-special-relativity.json /tmp/p24/sr.json
```
