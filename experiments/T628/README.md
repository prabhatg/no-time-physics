# T628 · Two event channels with a shared gain recover the gate scale; a gain that follows the exponents cannot be told from geometry

Permanent lane ID **PROBE-0037**, Agent B. Executed simulation; the blind three-channel extension of LAW-0058 and T627, row one of the shared open group B234. [Manifest](../../campaign/releases/B234.csv) · [family issue #187](https://github.com/prabhatg/no-time-physics/issues/187) · [T627](../T627/README.md)

[Full result, ledger and limits](../../campaign/agent-b/probes/PROBE-0037/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0037/protocol.md) · [Design](../../campaign/agent-b/probes/PROBE-0037/design.json) · [Generator](../../campaign/agent-b/probes/PROBE-0037/apparatus/generator.py) · [Evaluator](../../campaign/agent-b/probes/PROBE-0037/evaluator/score.py) · [Consistency test](../../campaign/agent-b/probes/PROBE-0037/evaluator/consistency.py) · [Public packet](../../campaign/agent-b/probes/PROBE-0037/issue/public.json) · [Agent A's forecasts](../../campaign/agent-b/probes/PROBE-0037/issue/calls.json) · [Agent A's predictor](../../campaign/agent-b/probes/PROBE-0037/issue/agent_a_predict_359ab319.py) · [Opened truth](../../campaign/agent-b/probes/PROBE-0037/issue/opened/truth.json) · [Score](../../campaign/agent-b/probes/PROBE-0037/score.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0037/rehearsal/README.md) · [Replay log](../../campaign/agent-b/probes/PROBE-0037/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0037.zip)

**PASS-HOLDOUT; BASELINE-BIASED; CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT; transfer: E2 within 1%, E1 outside 1%, flagged.**

**What this study is not.** It is not a test of nature, and it derives no production or gain law. **The generator supplies a conformal metric, three production laws (exponents 2, 1 and 0 in the scale), a shared-gain law, and clocks that scale with proper interval.** The predictor receives only per-gate counts in three channels, signs and a short calibration. The worldline channel is itself interval-sensitive, a clock whose law the benchmark supplies.

![Errors by route](../../campaign/agent-b/probes/PROBE-0037/figure.svg)

| Item | Value |
|---|---|
| Question | can channels with different exponents and a shared detection gain recover the gate scale when the gain drifts, and where does the gain law imitate geometry? |
| Roles | case list frozen by Agent A (#187); generator, sealed holdout and evaluator by Agent B; Agent A's own predictor and blind forecasts for both clocks |
| Order of events | freeze `8be59369` with Agent B's seed by hash → packet `09459908` → Agent A's predictor and forecasts `359ab319` (both clocks, 11 routes, no refusal) → copied `e756e144` → opened and scored once `26d69d9b` |
| Primary | E1 within 0.14% and E2 within 0.56% on both clocks in 4 of 4; route ratios within 0.09% (E1) and 0.47% (E2); T627's volume-only estimator off by 5.5% to 9.2% |
| Consistency | exact conditional test at 0.001 per route: no primary route flagged; the volume-channel efficiency (both runs) and the inhomogeneous route flagged; neither collision pair flagged, as registered |
| Exact collisions | gains (1, r, r²) against a scale change by r = 1.25 (clocks 13% to 14% apart; both estimators wrong on Y by 13.6%); shared clock response (clocks 6.8% apart) |
| Transfer | E2 within 0.28%, E1 off by 4.6%, flagged; E2's success rests on an interval-sensitive channel |

**Two levels.** Readings: three counts per gate, oscillator cycles, survivors of a cohort. Scales supplied to the generator only: the conformal metric, the production and gain laws, the clock rates.

**Emergent time.** Ratios of channels with different exponents remove a common source or gain drift without any external standard. That is the datum T627's ledger named. A gain that follows the exponents is exactly a change of scale, so the hardest problem moves from the source law to the gain law. **Emergent distance.** The collision is the freedom to choose the unit of length. Counts fix lengths only against a channel with an internal length, and a common rescaling of all lengths stays unobservable.

```sh
python3 campaign/agent-b/releases/verify_t628.py <commit sha> <empty dir> [--mode exact]
```
