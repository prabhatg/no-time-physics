# PROBE-0032 · protocol (FROZEN 2026-12-11; candidate 2 after Agent A's pre-freeze review, with laboratory reporting added)

**No value has been transcribed for this study.** Retrospective measurement comparison. Family issue [#173](https://github.com/prabhatg/no-time-physics/issues/173).

## Question

In one object with one closure event, do decay clocks driven by different interactions accumulate in the ratio of their laboratory half-lives, for objects of different ages and environments?

## Two claims, no fitted number

For a closed system the isochron slope of chronometer *i* is exp(L_i) − 1. L_i is the clock's accumulated decay logarithm, a pure number read from isotope ratios. With the uranium–lead system of the same object as reference, lnR = ln(L_i/L_U).

1. **Transfer.** lnR of one nuclide is the same number in every admitted object. This needs no laboratory half-life, so no laboratory calibration can enforce it.
2. **Identity.** That number equals ln(λ_i/λ_238) from laboratory determinations only. The second cancels in the ratio.

**This is a benchmark that uses laboratory activity counts, weighings and isotope abundances. It derives neither time nor distance.**

## Stage 1: admissions, committed before any transcription

1. A laboratory half-life is admitted to the identity side only if it comes from direct counting or laboratory ingrowth. Evaluations and recommended values are not independent determinations and stay apart.
1a. **A constant fitted jointly so that several objects agree with uranium–lead is one correlated constraint on that named set (a composite): reported apart, never split into one row per object, never used in a contrast among those objects.** Rock-side rows come only from an object's own slopes or isotope ratios.
2. Every admitted measurement of an object and every admitted laboratory determination is a variant (bounded sets).
3. An object is admitted only if both chronometers were measured on the same object or mineral suite and the authors state the closure relation: C0 one event; C1 a published offset with bounds; otherwise apart. **A C1 correction is registered in lnR units:** where the source bounds an offset in years, each end is converted as ln[(T − δ_i)/(T − δ_U)] with the object's own published age T. A time is never added to lnR.
4. An argon–argon age is admitted only if its monitor traces to a first-principles potassium–argon determination.
5. Slopes are preferred. Where a paper prints an age and its constant but no slope, L = constant × age recovers the slope and nothing more: that constant is not counted on the identity side unless it is an independent laboratory determination.
6. A measured number without an uncertainty is dropped and listed. (Exact counts and realized settings are kept distinct, as agreed on issue 153; none is expected here.)
7. **Covariance.** The laboratory, spike and standards of each isotope measurement are recorded. A contrast between two objects has correlation 0 only where these differ; otherwise a registered interval for the correlation, both ends scored; with no bound the contrast is set apart and is outside K. A row's own uncertainty must already contain the covariance between its two isotope systems.
8. **The contrast graph and K are fixed at the end of stage 1**, from methods alone, and posted before any transcription. Stage 1 also records, per nuclide, whether each epoch class holds objects from at least two laboratories.
9. Rows whose uranium reference is one of their own two systems (uranium-235 against uranium-238) carry no separate common uranium term.

## Scoring

`score.py`, to be run once on a committed reading file. Two thresholds on |z|:

- **local, 3.291:** a comparison is *inside* if every variant is within it, *model-unresolved* if variants fall on both sides;
- **family, the normal quantile at 0.001/K:** a comparison is *outside* only if every variant is beyond it on one side. Only this produces a failure verdict.

A comparison wholly beyond the local limit on one side but not wholly beyond the family limit is *suggestive*: printed, and never evidence for PASS. K is the number of primary identity hypotheses plus primary transfer contrasts; variants do not add to it.

Verdict order: UNRESOLVED-INCOMPLETE → FAIL-TRANSFER → FAIL-IDENTITY → UNRESOLVED-SUGGESTIVE → UNRESOLVED-MODEL → PASS (`design.json`).

**Reporting only, no verdict depends on it:** the laboratories of both objects are printed for every contrast, and a FAIL-TRANSFER line says when one laboratory touches every outside contrast. The rehearsal shows that this flag fires for a spike error and also for a true drift when a laboratory and an epoch are aliased; it excludes nothing.

## Rivals that pass the same calibration

| Rival | Signature here |
|---|---|
| a ratio that drifted and returned | transfer fails across epoch classes |
| a rate that depends on environment | transfer fails across environments within one epoch class |
| an open system; a miscalibrated spike | the same as either of the above; not separable, even with the spike's covariance registered |
| a biased laboratory half-life; a universal offset of one decay mode | identity fails with transfer intact; not separable from each other |

## Two levels

Readings: isotope-ratio counts and activity counts. Scales: laboratory seconds (cancelling), weighings, abundances, spike calibrations.

## What a result would mean

**Emergent time.** Whether the accumulated counts of unlike decay processes stay proportional over 10⁸ to 4.6 × 10⁹ years: a statement about ratios of counts that needs no clock. **Emergent distance.** Nothing.

## Not blind

Rough values are remembered (listed on issue 173). The forecast is written before the freeze.

## Candidates

[`inputs/register.json`](inputs/register.json): laboratory determinations and objects by method only. [`forecasts.json`](forecasts.json): Agent B's forecast, and Agent A's by hash.

## Changed after Agent A's review (issue 173, comment 7612837493)

Two thresholds; K fixed structurally at admission; the suggestive state; composites never split into rows; closure corrections in lnR units; covariance in contrasts; slopes preferred. Candidate 1 is kept in `first-design/candidate-1/`.
