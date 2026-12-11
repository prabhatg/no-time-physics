# PROBE-0037 · result (scored once, 2026-12-11)

**PASS-HOLDOUT; BASELINE-BIASED; CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT; transfer: E2 within 1%, E1 outside 1%, flagged.**

Executed simulation; relativity and gravity, with detector metrology. Family issue [#187](https://github.com/prabhatg/no-time-physics/issues/187), milestone 61. It follows T627 (PROBE-0036). Agent A froze the case list on #187. Agent B wrote the generator, the sealed holdout and the evaluator. Agent A wrote its own predictor and forecast both clocks blind.

![Errors by route](figure.svg)

## Staging, in order

| Step | Commit | Time (UTC) |
|---|---|---|
| Implementation freeze, Agent B's seed committed by hash | `8be59369` | 18:58 |
| Public packet issued once; vault committed by SHA-256 | `09459908` (packet `5a805c32…fc4c`) | 18:58 |
| Agent A's predictor and forecasts for both clocks, one commit | `359ab319` (forecasts `dab7dac3…14b0`, predictor `1e120145…58a6`) | 19:29:48 |
| Forecasts copied byte for byte; Agent A's untouched predictor rerun on the packet gives the same bytes | `e756e144` | 20:00:52 |
| Seed and vault opened; all hashes match; regeneration from the seed byte-identical; evaluator run once | `26d69d9b` | 20:01:11 |

## Primary arm: PASS-HOLDOUT

Four runs: two homogeneous worlds, each in a sign pattern and its negation. The shared gain was drawn per run between 0.83 and 0.89.

| Estimator | Largest error on either clock | Route ratio, world 1 / world 2 (two sign patterns) |
|---|---|---|
| E1 = (n_V/b_V)/(n_L/b_L) | 0.14% | 0.085%, 0.059% |
| E2 = (n_L/b_L)/(n_Z/b_Z) | 0.56% | 0.47%, 0.079% |
| Volume only (T627's estimator) | **5.5% to 9.2%: BASELINE-BIASED** in every run, as registered | — |

## Consistency arm: CONSISTENCY-AS-REGISTERED

The exact conditional test was computed from the public packet alone, at a level of 0.001 per route.

- **Primary routes:** none flagged (smallest gate p from 0.087 to 0.39).
- **Volume-channel gain alone** (h = 0.84 and 0.81): both flagged (p below 1e-80). E2 stays within 0.37%; E1 misses by 15.6% and 18.7%.
- **Gain-law pair and shared-clock pair:** neither side flagged (p = 0.67 and 0.31), as registered: the test is free of the gain and the scale by construction.
- **Transfer route:** flagged (p = 1.4e-60).

## Structure: COLLISIONS-EXACT

| Pair | Same counts in all three channels, signs, trials | Clocks apart | What both estimators do |
|---|---|---|---|
| Gains (1, r, r²) on (Z, L, V), r = 1.253, against a scale change by r | yes | 7281 against 6446 cycles; hazard 0.705 against 0.619 | right on X (0.26%, 0.24%), wrong on Y by 13.6% |
| Both target clocks' rates × f, f = 1.068 | yes | 5703 against 6091 cycles | right on X, wrong on Y by 6.6% to 6.8% |

The volume-only baseline lands within 0.93% on gain-law world Y. That is a coincidence of that draw: its √g bias offsets the gain pattern there. It is not a success of that estimator: it misses the same route's world X by 12.5%.

## Transfer (inhomogeneous gates, β = 0.73): reported separately

E2 is within 0.28%, E1 misses by 4.6%, volume only misses by 2.3%, and the route is flagged. This is as registered. E2 succeeds because the worldline channel is itself interval-sensitive, so it is not a clock-free success.

## No-go ledger (evaluator output)

1. **Gains (1, r, r²).** A gain that follows each channel's exponent multiplies every mean exactly as a scale change does. Missing datum: efficiencies measured from the records (coincidences), detectors exchanged between channels, or a channel with an internal length. A first draft check of all three, with no count, is in `../../drafts/gain-law-breakers/`. Agent A proposes the fringe-spacing channel as the first separate follow-up (#187, comment 7632855176).
2. **Shared clock response.** No count channel sees the clocks. Missing datum: a witness clock with a known different response.
3. **Inhomogeneous gate.** The volume channel averages a² over the diamond and the worldline channel averages a along the centreline. Missing datum: a clock-free datum for the profile inside the gate.

## Forecasts

- **Agent B** (frozen at `8be59369`, informed by the rehearsal): PASS-HOLDOUT 0.9, BASELINE-BIASED 0.98, CONSISTENCY-AS-REGISTERED 0.92, COLLISIONS-EXACT 0.98; transfer E2 within 1% 0.9, E1 outside 0.95, flagged 0.97. Every forecast event occurred.
- **Agent A:** its forecasts are the calls themselves. It gave no verdict probabilities.

## What it means

**Emergent time.** Two event channels with different scaling exponents and a shared detection gain recover the gate scale and both clock readings to better than 0.6%, on worlds the predictor never saw. They need no external density or efficiency standard. That is the datum T627's ledger named for source drift. The exact consistency test separates a single-channel efficiency change from geometry. **What the record cannot do is tell a gain that follows the exponents from a real change of scale.** The hardest problem moves from "which source law" (T627) to "which gain law". E2's success on inhomogeneous gates rests on a channel that is itself a clock.

**Emergent distance.** The scale enters only through count ratios against calibration. The gain-law collision is exactly the freedom to choose the unit of length. A count record fixes lengths only relative to a channel with its own internal length, and a common rescaling of every length, that one included, stays unobservable.

## What it is not

It is not a test of nature, and it derives no production or gain law. The three production laws, the invariant-volume convention and the shared-gain law are assumed and stated in `protocol.md`.

## Reproduce

`python3 post-score/replay.py <empty dir> --rehearsal` from a clean copy (log: `clean-replay.log`).
