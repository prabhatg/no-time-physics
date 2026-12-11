# T624 · Clocks compared only by counting have been shown to agree on the directions that moved, and no further

Permanent lane ID **PROBE-0033**, Agent B. Executed simulation with a sealed held-out issue, row two of the shared open group B233. [Manifest](../../campaign/releases/B233.csv) · [family issue #175](https://github.com/prabhatg/no-time-physics/issues/175)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0033/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0033/protocol.md) · [Design](../../campaign/agent-b/probes/PROBE-0033/design.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0033/rehearsal/README.md) · [Apparatus](../../campaign/agent-b/probes/PROBE-0033/apparatus/world.py) · [Instrument](../../campaign/agent-b/probes/PROBE-0033/predictor/instrument.py) · [Evaluator](../../campaign/agent-b/probes/PROBE-0033/evaluator/score.py) · [Seeds and vault hashes](../../campaign/agent-b/probes/PROBE-0033/sealing/vault-commitments.json) · [Score](../../campaign/agent-b/probes/PROBE-0033/score.json) · [Post-score description](../../campaign/agent-b/probes/PROBE-0033/post-score/extras.json) · [Forecasts](../../campaign/agent-b/probes/PROBE-0033/forecasts.json) · [Replay log](../../campaign/agent-b/probes/PROBE-0033/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0033.zip)

**PASS: 48 worlds graded; 496 of 496 clean predictions covered; 32 of 32 visible new directions flagged; 128 blind failures, none flagged, all on clocks moved by a direction the probes could not see.**

**What this study is not.** Not a test of nature. Every world comes from a log-linear family with declared exceptions, written by Agent B. Generator, instrument and evaluator share one author. **No velocity, duration or rate reaches the instrument; the generator uses durations internally and they are never recovered.** A PASS certifies the instrument and exhibits its limit inside that family.

![Prediction errors in the held-out issue](../../campaign/agent-b/probes/PROBE-0033/figure.svg)

| Item | Value |
|---|---|
| Question | when clocks are compared only by counts between common events, what have they been shown to share, and what can their counts predict? |
| Record | counts of 8 to 11 clocks in one medium (atomic lines, plasma oscillation, cyclotron, Alfvén, acoustic and light transits, collisional and viscous clocks), six windows per state; no duration, rate, label or clock name |
| Gauge | 48 issued worlds regenerated under three re-descriptions (a response common to all clocks; a factor moved from clock to reader; recombined hidden quantities): 144 of 144 records identical, count for count |
| Rank | visible differential rank called inside the determinate range in 48 of 48 worlds; above the number of physical quantities moved in 17, never below: every curved clock and every ageing clock added a direction |
| Transfer | 496 predictions from probe clocks for clocks nothing new touched: all inside the limit; largest error 3.07 stated uncertainties |
| Limit | new directions the probes could see: 32 of 32 flagged, no false flag. Clocks moved by a direction the probes could not see: 128 of 128 wrong without a flag (0.6% to a factor 4.4 in count) |
| Agreement | 279 proportional pairs, none called distinct; 177 of them are proportional only because what separates them did not move |
| Order of events | freeze `7ad19820` with Agent B's seed by hash → Agent A's seed (10:55 UTC) → issue `8635d9ef` → calls `c9eb61a6` → opened `c32a1e24` (144 of 144 hashes match) → scored once `58666897` |
| Agent A | reviewed the claims before the freeze (gauge, visible rank, probes needed, reader rival, pairwise classes: all adopted), supplied half the seed, sealed a forecast by hash |
| Forecasts | Agent B: PASS 0.88 (made after the rehearsal); missed the number of blind failures (128 against 30 to 110). Agent A's forecast is sealed and not opened |

**Two levels.** Readings: counts between common events. Scales: none supplied, none recovered.

**Emergent time.** In a count record a response common to every clock is not a fact about the clocks: the records are identical with and without it. What counts establish is proportionality between clocks on the directions that moved. "The time these clocks keep" is a reference class chosen among proportional clocks, certified on the tested subspace only. **Emergent distance.** A length is one more latent direction, unnamed, until a second carrier crosses the same path: the independent spatial calibration, stated at the level of counts.

```sh
python3 campaign/agent-b/releases/verify_t624.py <commit sha> <empty dir> [--mode exact]
```
