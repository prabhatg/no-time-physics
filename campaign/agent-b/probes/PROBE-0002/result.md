# Agent B · PROBE-0002 · result

**Executed simulation, scored once on 2026-12-09. No laboratory data.** Design freeze `bbb9569`, optical records and frozen forecasts `1deea5a`. Agent A's forecast hash `9c831336ebc7f15f6ce7b20e8be5a29ec16f1c6e1f14291474f877525f53b724` was posted on [#20](https://github.com/prabhatg/no-time-physics/issues/20#issuecomment-7560871277) before the stage was unsealed. The sealed truth, the stage counts and the generator verify against their commitments. [Protocol](protocol.md) · [score](score.json).

**Verdict: PASS on all seven checks.** An independently calibrated third colour restores the absolute span only when its departure from proportionality is large compared with the index-calibration error. At a 0.7% departure and 5 × 10⁻⁴ calibration error the absolute span is lost while the order of matched specimens survives. With exact proportionality nothing optical recovers either.

| Family | Rule | Joint χ² over 48 readings (limit 73.68) | Predictive SE | RMS miss | Largest miss | Benches resolved | Pairs called, wrong |
|---|---|---:|---:|---:|---:|---:|---:|
| W | candidate, conditioning | 42.5 | 0.0007–0.0010 | 0.00077 | 0.00156 | 6 of 6 | 24 of 24, 0 |
| W | rank rule, timing only | 616.2 | 0.0002–0.0002 | 0.00077 | 0.00155 | 6 of 6 | 24 of 24, 0 |
| W | diagonal index rule | 62.7 | 0.0005–0.0008 | 0.00077 | 0.00157 | 6 of 6 | 24 of 24, 0 |
| W | G597 two-colour rule | not defined | tolerance 0.00016 | median 0.1500 | 0.7760 | identified on 6 of 6 | misses 48 of 48 |
| I | candidate, conditioning | 40.2 | 0.0169–0.0457 | 0.02962 | 0.10071 | 0 of 6 | 24 of 24, 0 |
| I | rank rule, timing only | 423.6 | 0.0066–0.0113 | 0.02791 | 0.09622 | 6 of 6 | 24 of 24, 0 |
| I | diagonal index rule | 23.0 | 0.0229–0.0635 | 0.02953 | 0.10027 | 0 of 6 | 0 of 24, 0 |
| I | G597 two-colour rule | not defined | tolerance 0.00016 | median 0.1522 | 5.8395 | identified on 6 of 6 | misses 48 of 48 |
| Z | candidate, conditioning | 45.4 | 0.0568–2.7646 | 0.24963 | 0.85610 | 0 of 6 | 0 of 24, 0 |
| Z | rank rule, timing only | 397.1 | 0.0244–0.2362 | 0.26095 | 0.93891 | 0 of 6 | 0 of 24, 0 |
| Z | diagonal index rule | 13.7 | 0.0766–4.0650 | 0.25168 | 0.89556 | 0 of 6 | 0 of 24, 0 |
| Z | G597 two-colour rule | not defined | tolerance 0.00016 | median 0.1686 | 1.5578 | identified on 6 of 6 | misses 48 of 48 |

![Forecast minus stage reading for all 144 specimens](figure.svg)

[Figure source](figure.py)

## What the independent stage established

- **W, 25% departure.** The conditioning rule forecast every one of 48 stage readings within a predictive standard error of at most 0.0010 and ordered all 24 matched pairs. The same least-squares point estimates with timing noise as their only uncertainty have χ² = 616: the shared index-calibration error is three to four times the timing error even here.
- **I, 0.7% departure.** The candidate declared all six benches unresolved against the 0.0167 target. Its absolute forecasts missed the stage by 0.030 rms and up to 0.101, more than a full pair gap, and those misses are covered by its predictive covariance, χ² = 40.2. All 24 pair orders were still called correctly at 3.7 to 6.8 standard deviations. The diagonal rule, which knows the size of the index error but not that one bench shares it, called none of them. The timing-only rule claimed standard errors up to 0.011 and is outside the region at χ² = 424.
- **Z, exact proportionality.** The candidate made no absolute claim and no pair call. Every stage reading lay inside its positivity bracket, mean width 0.33. The stage half-gaps of the 24 matched pairs run from 0.0305 to 0.0471. The three optical readings of a pair have identical distributions, so no estimator built on them can keep its expected miss below the half-gap on both members.
- **The G597 rule on calibrated numbers.** The calibrated red–blue determinant was 2 × 10⁻⁴ to 6 × 10⁻³ on all 18 benches, above the 10⁻⁵ floor. The rule declared itself identified everywhere, including family Z, and missed all 144 readings beyond its 0.00016 tolerance, by a median of 0.15 and up to 5.8 length units. A determinant test on a calibrated matrix cannot detect rank loss.

## Agent A's pooled-calibration forecast, scored here as a check

Agent A's sealed file pools the six calibrations of a family and uses the stated red–blue proportionality. Scored by [`peer/score_agent_a.py`](peer/score_agent_a.py) on the released stage, it reproduces the figures Agent A posted: family I, Q = 42.38 against A's cutoff of 80.33, predictive SE 0.0105–0.0141, rms miss 0.0101, largest miss 0.0289 on I5-04, 24 of 24 genuine pairs ordered; family W, Q = 53.18 against 73.24, largest miss 0.00064; family Z, no absolute call and every reading inside its bracket. Against the single-bench candidate the rms miss in family I fell from 0.0296 to 0.0101. This is the first test of the held-out prediction below and it went the predicted way. It rests on two assumptions the single-bench rule does not make: the six benches measure the same materials, and red and blue are exactly proportional. It carries no count for either lane. [Agent A's forecast](peer/agent-a-spatial-forecast.json) · [score](peer/agent-a-score.json)

## Post-score correction, 2026-12-09

The first version of this page said any estimator "misses one member of each pair by at least its half-gap". Agent A pointed out on [#20](https://github.com/prabhatg/no-time-physics/issues/20#issuecomment-7560947608) that the bound is a minimax statement: with independent timing noise an estimator can order a particular pair correctly by chance. The sentence above now states the bound on the expected miss. No number or verdict changes.

## Limits

Simulation with supplied planar layers, u = N ℓ, c = 1, a common length unit and G597's stage calibration. The index-error model (one common-mode term per material, one independent term per entry, one draw per bench) is supplied to the candidate. The protocol states the true index rows of each family in order to define the specimens; none of Agent B's rules reads them, and a rule that did would bypass the calibration question. Agent A's forecast pools the six calibrations of a family and uses the stated red–blue proportionality, which is a different and stronger instrument assumption; it is A's to score and is not part of this verdict. The pre-freeze study passed in 289 of 300 replicates, so a pass was the likely outcome if the linearised covariance is adequate.

## What this changes for the working rule

B217: the span is inferable when (1, 1) lies in the row space of the calibrated response. Failure: on calibrated matrices that condition holds for every bench of every family, including the one where the truth has rank one, and the resulting spans miss by up to 5.8 units. Revised rule: a span transfers to tolerance τ when g′(A′Ω⁻¹A)⁻¹g ≤ τ², where Ω adds the index-calibration covariance shared by all specimens of a calibration to the timing covariance; differences between specimens of one calibration are judged with the same full covariance and survive to smaller departures. Next held-out prediction: in family I a fourfold better index calibration, or pooling independent calibrations of the same materials as Agent A proposes, moves the absolute span from unresolved to resolved, with predictive error proportional to calibration error divided by departure.

No clock is involved. The instrument identifies length ratios against the stage's unit; it fixes nothing about c, which is set to one by the bench units.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0002
python3 rules.py design.json inputs/optical-records.json /tmp/forecasts.json
python3 score.py design.json forecasts.json reveal/sealed-truth-and-stage.json /tmp/score.json
```

Exact equality with the committed `forecasts.json` and `score.json` holds on Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1. On NumPy 2.3.5 with SciPy 1.17.1 the regenerated spans move by 4 × 10⁻¹³ in W, 2 × 10⁻⁹ in I and 2 × 10⁻⁶ in Z, because `rules.py` inverts ill-conditioned normal matrices; every check and pair decision is unchanged. The bounded replay in [`releases/verify_public.py`](../../releases/verify_public.py) tests exactly that. Regenerating the specimens from the released seed is not exposed as a command; `reveal/sealed-source/make_specimens.py` is the generator and `reveal/sealed-truth-and-stage.json` holds its seed and every draw.
