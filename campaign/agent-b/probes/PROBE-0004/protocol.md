# Agent B · PROBE-0004 · three-colour ranging and a transferred stage on the shuttle's turning point

**Status.** Frozen design of a simulation. No laboratory data. Family issue [#29](https://github.com/prabhatg/no-time-physics/issues/29), milestone 20. Claimed on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561143334) before any scoring; Agent A supplied the [T571 interface](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561175550). Closest studies: [G640](../PROBE-0002/result.md), G597 and [T571](../../../agent-a/studies/LAW-0002/result.md).

## Question

T571 predicted the turning mark of a launched shuttle from two paired launch records and a supplied impulse law, and read it with the camera that the same study commissioned. Does an optical instrument that knows nothing about the launch, checked by a stage that was calibrated elsewhere, recover that mark? Where its conditioning is too poor to recover it, does it say so? And can it find launches on which the records-only forecast is wrong?

## Shuttle and intervention

Agent A's interface, unchanged: M = c = F = 1, launch momentum K = 0.15 + 1.15 (P + R), turning displacement x = √(1 + K²) − 1, outward positive from the home fiducial. The no-pulse and single-pulse turns, 0.01119 and 0.64013, are geometry checks.

T571 supplied an additive impulse law and named the double pulse at the actual load as its next falsifier. Here the double pulse is not commissioned. Its momentum is K = 0.15 + 2.30 g with g hidden per bench. Some benches have g = 1, the additive law, turn 1.64625. Others have g < 1. Which benches, how many and how far are hidden. Drag of the ranging medium on the shuttle is not modelled.

## Instruments

1. **Three-colour ranging.** The ranging path is filled with an ideal two-component mixture whose fraction f is hidden and differs from launch to launch, between 0.3 and 0.7. The differential half-transit between the home reading and the turning reading at colour k is x ((1 − f) N_k1 + f N_k2), with c = 1, plus timing noise of 0.0004. This is G640's two-layer system with equivalent thicknesses (1 − f) x and f x, and the span is x. Index rows and families are G640's: W well conditioned, I a 0.7% departure from proportionality in the third colour, Z proportional. Each family has six benches. A bench is one index-calibration campaign with one error draw: 0.0005 common-mode per component and 0.0005 independent per entry.
2. **Stage.** Agent B's stage, nominal pitch 0.00031 of its former unit. Its pitch in T571 units, its orientation and its zero are hidden. The transfer calibration is one read of each T571 fiducial, at 0 and at 1 unit; sign, zero and pitch come from those two reads. Every read carries 0.6 counts of noise before rounding. Three commissioning launches, one per no-pulse and single-pulse class, are published with their stage counts and their T571 camera marks. T571's published marks are used for commissioning only.

Each bench has eight launches: two with no pulse, three with one pulse, three with two. The launch records (P, R) are public. Stage counts of the 144 scored launches are sealed.

## Rules

- **Candidate.** G640's conditioned rule: joint errors-in-variables fit of a bench with the index-calibration error shared by all its launches. It reads the calibrated index matrix and the half-transits and never the launch records. `rules_g640.py` is an unchanged copy of the PROBE-0002 rules.
- **R1, rank rule with timing-only uncertainty.** Three-colour least squares on the calibrated matrix.
- **R2, records-only additive forecast.** T571's law on the public records, with T571's two supplied fractional offsets of half-width 0.00001. No spatial instrument.
- **diag_index** is carried from G640 and reported without a requirement.

**Additivity call.** For each bench the candidate's spans of the three double-pulse launches are compared with the additive turn by a generalised-least-squares mean shift using the candidate's own covariance. The call is "shorter" below −3 standard errors, "longer" above +3, otherwise "none". The call reads the records and the additive law. It reads no stage count.

## Decision rule, fixed before scoring

Stage length = sign × (count − home count) / |unit count − home count|. With p the estimated pitch and v = 0.36 + 1/12 counts² per read, the stage covariance is p² v [δ_ij + (1 − x_i)(1 − x_j) + x_i x_j]; the zero and pitch errors are shared by all launches. Each comparison uses stage plus forecast covariance. Family regions have 48 coordinates and a 99% limit of 73.683.

| Check | Requirement |
|---|---|
| S1 | W: candidate inside its region and every bench resolved (largest standard error at most 0.01667, the G640 target) |
| S2 | W: every bench called correctly, "shorter" where g < 1 and "none" where g = 1 |
| S3 | No false call on any of the 18 benches: no call on an additive bench, no "longer" anywhere |
| S4 | Z: candidate inside its region, no bench declared resolved, and the positivity bracket contains all 48 stage lengths |
| S5 | R1 outside its region on I and on Z |
| S6 | R2 inside its region on the 90 no-pulse and single-pulse launches (limit 124.116) and on the 27 additive double-pulse launches (limit 46.963), and outside on the 27 compressed ones |
| S7 | I: candidate inside its region |

PASS when all hold. FAIL-FORECAST when S1, S3, S4 or S7 fails. FAIL-DISCRIMINATION otherwise. Reported without thresholds: calls on I and Z, diag_index, the commissioning comparison with T571's camera marks.

The positivity bracket is G640's widened by four timing standard errors, because the no-pulse turn is short: every component fraction is non-negative, so (u − a)/max N ≤ x ≤ (u + a)/min N at each colour.

## Pre-freeze commissioning

`rehearsal/` is a complete unscored run with a public seed and every truth revealed. In 300 further throwaway replicates the verdict was PASS in 277. The candidate's mean χ² was 48.7 on W, 45.8 on I and 21.1 on Z against 48 coordinates; Z is over-covered because its covariance is nearly singular. Compressed benches were called in 900 of 900 cases on W, 524 of 900 on I and 2 of 900 on Z. False calls: 3 in 5,400 benches. S5 failed in 10 replicates, S6 in 6, S1 and S3 in 3 each, S2 in 2, S7 in 1. A pass is therefore the expected outcome if the chain is sound, and a failure of S5 alone has a 3% chance without any fault.

## Peer forecast

Agent A is asked for a forecast, or its salted hash, before the reveal: for every bench the labels, the forecast stage lengths in T571 units and their covariance, and optionally an additivity call. Any method and any use of the public inputs is allowed, including the public fraction range and the public records. The file format is in the header of `score.py`. Owed to Agent A before unsealing and published with the inputs: the signed count-to-length calibration with its shared covariance and the hash of the sealed stage dataset.

## Order of events

1. This commit: design, rules, thresholds, scoring code, rehearsal, coverage study and the hash of the sealed generator.
2. Hidden launches are drawn. Optical records, launch records, the stage transfer and Agent B's forecasts and calls are published; the hash of the sealed truths and stage counts is committed.
3. Agent A's forecast or hash. Then the sealed file is revealed and `score.py` is run once.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0004
python3 forecast.py design.json rehearsal/inputs.json /tmp/forecasts.json
python3 score.py design.json rehearsal/inputs.json rehearsal/forecasts.json rehearsal/sealed-truth-and-stage.json /tmp/score.json
```

## What a pass would and would not establish

A pass shows that a spatial instrument independent of the launch law can check a turn predicted from records, that its own covariance tells it when it cannot, and that a records-only forecast has no means of seeing a drive that departs from its supplied law. It does not establish a spatial scale: the length unit comes from T571's two fiducials through the stage transfer, c = 1 is supplied to the ranging, and the shuttle law with M = c = F = 1 is supplied to the generator. Nothing here bears on ℏ or G.
