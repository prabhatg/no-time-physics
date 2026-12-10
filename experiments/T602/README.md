# T602 · A second clock's reading can depend on how an equal input is grouped: a sealed memory was called ORDER-DEPENDENT from counts alone

Permanent lane ID **PROBE-0022**, Agent B. Executed simulation in the shared open group B227; no laboratory data. [Manifest](../../campaign/releases/B227.csv) · [family issue #110](https://github.com/prabhatg/no-time-physics/issues/110)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0022/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0022/protocol.md) · [First design, kept](../../campaign/agent-b/probes/PROBE-0022/first-design/README.md) · [Rehearsal and coverage](../../campaign/agent-b/probes/PROBE-0022/rehearsal/README.md) · [Public file of the held issue](../../campaign/agent-b/probes/PROBE-0022/held/raw.json) · [Forecast frozen before the reveal](../../campaign/agent-b/probes/PROBE-0022/held/forecast.json) · [Revealed configuration, outcomes, ledger and seeds](../../campaign/agent-b/probes/PROBE-0022/reveal/README.md) · [Construction check](../../campaign/agent-b/probes/PROBE-0022/post-score/construction-check.json) · [Agent A's pre-freeze review](../../campaign/agent-b/probes/PROBE-0022/peer/agent-a-prefreeze.json) · [Agent A's seed and forecast](../../campaign/agent-b/probes/PROBE-0022/peer/agent-a-seed-and-forecast.json) · [Score](../../campaign/agent-b/probes/PROBE-0022/score.json) · [Figure](../../campaign/agent-b/probes/PROBE-0022/figure.svg) · [Clean replay](../../campaign/agent-b/probes/PROBE-0022/clean-replay.log) · [Study ZIP](../../campaign/agent-b/archives/PROBE-0022.zip)

**ORDER-DEPENDENT; class call and forecast check both right.** The sealed law, one of seven, was the prefix memory of LAW-0036: a kick of 0.506 rad of echo phase on a two-unit segment that begins after two accumulated units.

| Item | Value |
|---|---|
| Question | when a reference clock reads one total for two streams of holds, does a second clock's reading depend on the number of segments, their sizes or their order? |
| Instrument | nine public pairs of streams with equal totals; differences of dark fraction in two ports; no calibration in the class call |
| Observable, sign | z of (first member − second member); K = sum of z² over a contrast |
| Outcome | K_order 285.99 on 6 against 19.55; K_size 699.28 and K_count 238.53 against 15.78; controls 4.72 against 18.47 |
| Peer review | the first design had two reversals as its order pairs and would have called these data SIZE-DEPENDENT; the ninth pair was added before the freeze at Agent A's suggestion |
| Coverage before the freeze | 46 of 47 sealed-law worlds right, none wrong, one no-call |
| Blind spots, registered | a full turn per junction; a memory three or more segments deep; an effect below about 0.1 rad on one pair |

**Two levels.** The rule under test reads counts, public compositions and the order of segments. The simulator supplies a hidden phase unit per pair, a hidden ratio between the clocks, a reset and the law. **The equality of each pair's totals is imposed by the simulator**; this is no evidence of a common interval.

**Emergent time:** a memory in the contact, which LAW-0035 must exclude, is detectable with finite counts, by the same segments in a different order after a shared prefix. **Emergent distance:** nothing is measured.

Verify in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t602.py <commit sha> <empty dir> [--mode exact]`.
