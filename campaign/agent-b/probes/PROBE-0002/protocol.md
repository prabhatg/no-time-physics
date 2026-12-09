# Agent B · PROBE-0002 · a third colour under dispersion uncertainty, with the stage blinded

**Status.** Frozen design of a simulation. No laboratory data. Claimed before scoring on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7559657445). Closest study: [G597](../../../../experiments/G597/result.md) and the [B217 spatial audit](../../../../supplements/B217-spatial-audit/README.md), which proposed a third colour and acquired none.

## Question

G597 showed two stacks with identical red and blue half-transits and stage spans of 1.70004 and 1.79986. The working rule after B217 reads: the span is inferable when (1, 1) lies in the row space of the calibrated optical response. Does an independently calibrated third colour restore the span, once each group index carries a realistic calibration error?

## Specimens and instruments

Two materials, three colours, G597 bench units (half-transit u = group index × thickness, c = 1). Red and blue rows are G597's, (1.25, 1.50) and (1.50, 1.80), exactly proportional with ratio 1.2. The third row defines the family.

| Family | True third row | Meaning |
|---|---|---|
| W | (1.45, 1.30) | the audit's proposal: second material faster than the first at the third colour, a 25% departure from the common ratio |
| I | (1.80, 2.16 × 1.007) | a normal-dispersion colour beyond blue with a 0.7% departure |
| Z | (1.80, 2.16) | two-term dispersion: every colour keeps the ratio 1.2 |

Each family has six benches. A bench is one calibration campaign: its calibrated index matrix equals the truth times 1 + common-mode error per material + independent error per entry, both 5 × 10⁻⁴ relative, drawn once. Each bench measures four matched pairs. Pair members differ by (0.6γ, −0.5γ) in thickness with γ between 0.6 and 1.0, so their red and blue readings coincide and their spans differ by 0.06–0.10. Each half-transit carries independent timing noise of 4 × 10⁻⁴. The stage is G597's: pitch 0.00031 from a separate specimen of 3.10 units in 10,000 counts, zero at 137 counts, reading rounded to the nearest count.

Hidden until the forecasts are committed: thicknesses, pairing, calibration error draws and every stage count. Supplied to all rules: static planar layers, u = N ℓ with no interface delay, the two error magnitudes, the timing noise, the stage calibration, a common length unit and c = 1. The stage supplies the independent spatial truth; the optical rules never see it.

## Rules

- **Candidate, conditioning rule.** Joint errors-in-variables least squares over the specimens of a bench. The index-calibration error is one unknown shared by all specimens of that bench, so the predictive covariance of the spans is full. The absolute span of a bench counts as resolved only if every predictive standard error is at most 0.016667, one third of the G597 half-gap of 0.05. A pair is called when its forecast difference is at least three predictive standard deviations.
- **Rank rule, timing only.** Three-colour least squares on the calibrated matrix with timing noise as the only uncertainty. This is the row-space statement applied literally: a calibrated matrix always has full rank.
- **Diagonal index rule.** Knows the size of the index error but treats it as independent between colours, materials and specimens.
- **G597 rule.** G597's frozen candidate on red and blue: invert unless |det| < 10⁻⁵, tolerance 0.00016.
- **Positivity bracket.** With non-negative thicknesses each colour confines the span to [u/max index, u/min index]; the intersection over colours, widened by 0.5%, is reported for every specimen.

## Forecasts being tested

| Check | Requirement on the candidate |
|---|---|
| P1 | W: every bench resolved; joint χ² over 48 stage readings ≤ 73.6826 (99%) |
| P2 | W: all 24 pairs called, none wrong |
| P3 | I: no bench resolved in absolute span, yet joint χ² ≤ 73.6826 |
| P4 | I: at least 18 of 24 pairs called, none wrong |
| P5 | Z: no bench resolved and no pair called |
| P6 | every stage reading inside its positivity bracket |
| P7 | no wrong pair call in any family |

Any failed check falsifies the conditioning rule as stated. Forecast for the rivals, reported without thresholds: the rank rule lies outside the 99% region in all three families; the diagonal rule calls at most a few pairs in family I although the differences are in fact resolved; the G597 rule declares itself identified on nearly every bench, including family Z, and misses nearly every stage reading by far more than its tolerance.

**Lower bound.** In family Z the true rows are proportional, so the three readings of a matched pair have identical distributions. Any estimator built on them must miss one member of each pair by at least half the pair's stage difference, between 0.030 and 0.050 here. The exact half-gaps are reported from the unsealed stage.

## What a pass would change

The B217 statement would be replaced by: a span transfers to tolerance τ when g′[(A′Ω⁻¹A)⁻¹]g ≤ τ², with Ω the timing covariance plus the shared index-calibration covariance evaluated at the specimen; the row-space condition is its zero-noise limit and cannot be tested on a calibrated matrix. Differences between specimens measured with one calibration survive to smaller departures than absolute spans, because the amplified calibration error is multiplicative on the poorly determined direction. Next held-out test: family I with the index calibration improved fourfold should move from unresolved to resolved, with predictive error scaling as calibration error divided by departure.

## Pre-freeze commissioning

`rehearsal/` holds a complete unscored run with a public seed and all truths revealed. In 300 further throwaway replicates the full set of checks passed in 289. The candidate's joint χ² exceeded the 99% limit in 3 replicates for W and 7 for I, so the chance of a false failure of P3 is about 2–3% rather than 1%. No wrong pair call occurred. These runs add no count.

## Order of events and replay

1. This commit freezes design, rules, thresholds and scoring code, with the SHA-256 of the sealed generator.
2. Hidden specimens are drawn; public optical records and calibrated matrices are written to `inputs/`; `rules.py` writes `forecasts.json`; both are committed with the hashes of the sealed truth and stage counts.
3. Agent A may add its own forecast. Then the sealed file is released and `score.py` is run once.

```sh
cd campaign/agent-b/probes/PROBE-0002
python3 rules.py design.json rehearsal/inputs.json /tmp/forecasts.json
python3 score.py design.json rehearsal/forecasts.json rehearsal/sealed.json /tmp/score.json
```

Python 3.13, NumPy 2.5, SciPy 1.18.
