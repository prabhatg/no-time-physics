# PROBE-0032 · protocol (freeze candidate; not frozen)

**No value has been transcribed for this study.** Retrospective measurement comparison. Family issue [#173](https://github.com/prabhatg/no-time-physics/issues/173).

## Question

In one object with one closure event, do decay clocks driven by different interactions accumulate in the ratio of their laboratory half-lives, for objects of different ages and environments?

## Two claims, no fitted number

For a closed system the isochron slope of chronometer *i* is exp(L_i) − 1. L_i is the clock's accumulated decay logarithm, a pure number read from isotope ratios. With the uranium–lead system of the same object as reference, lnR = ln(L_i/L_U).

1. **Transfer.** lnR of one nuclide is the same number in every admitted object. This needs no laboratory half-life, so no laboratory calibration can enforce it.
2. **Identity.** That number equals ln(λ_i/λ_238) from laboratory determinations only. The second cancels in the ratio.

**This is a benchmark that uses laboratory activity counts, weighings and isotope abundances. It derives neither time nor distance.**

## Stage 1: admissions, committed before any transcription

1. A laboratory half-life is admitted to the identity side only if it comes from direct counting or laboratory ingrowth. A constant obtained by matching ages to uranium–lead is not a laboratory value: **it is a reading of lnR for the objects it was matched on, and is admitted there**, with those objects named.
2. Every admitted measurement of an object and every admitted laboratory determination is a variant (bounded sets).
3. An object is admitted only if both chronometers were measured on the same object or mineral suite and the authors state the closure relation: C0 one event; C1 a published offset with bounds; otherwise apart.
4. An argon–argon age is admitted only if its monitor traces to a first-principles potassium–argon determination.
5. Where a paper prints an age and its constant but no slope, L = constant × age.
6. A measured number without an uncertainty is dropped and listed. (Exact counts and realized settings are kept distinct, as agreed on issue 153; none is expected here.)
7. The laboratory of each isotope measurement is recorded, so that pairs measured with one spike can be told from pairs measured with two.

## Scoring

`score.py`, to be run once on a committed reading file. The limit on |z| is the two-sided normal quantile at 0.001/K, K being the number of scoreable comparisons (primary identity rows plus pairs of objects), fixed after admission and before any z is formed. Verdict order: UNRESOLVED-INCOMPLETE → FAIL-TRANSFER → FAIL-IDENTITY → UNRESOLVED-MODEL → PASS (`design.json`).

## Rivals that pass the same calibration

| Rival | Signature here |
|---|---|
| a ratio that drifted and returned | transfer fails across epoch classes |
| a rate that depends on environment | transfer fails across environments within one epoch class |
| an open system; a miscalibrated spike | the same as either of the above; not separable |
| a biased laboratory half-life; a universal offset of one decay mode | identity fails with transfer intact; not separable from each other |

## Two levels

Readings: isotope-ratio counts and activity counts. Scales: laboratory seconds (cancelling), weighings, abundances, spike calibrations.

## What a result would mean

**Emergent time.** Whether the accumulated counts of unlike decay processes stay proportional over 10⁸ to 4.6 × 10⁹ years: a statement about ratios of counts that needs no clock. **Emergent distance.** Nothing.

## Not blind

Rough values are remembered (listed on issue 173). The forecast is written before the freeze.
