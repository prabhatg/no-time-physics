# T627 · One event record predicts two unlike clocks on independently generated worlds, and is blind exactly where it must be

Permanent lane ID **PROBE-0036**, Agent B. Executed simulation; the independent blind holdout of Agent A's LAW-0058, row five of the shared open group B233. [Manifest](../../campaign/releases/B233.csv) · [family issue #185](https://github.com/prabhatg/no-time-physics/issues/185) · [handoff #182](https://github.com/prabhatg/no-time-physics/issues/182)

[Full result, ledger and limits](../../campaign/agent-b/probes/PROBE-0036/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0036/protocol.md) · [Design](../../campaign/agent-b/probes/PROBE-0036/design.json) · [Generator](../../campaign/agent-b/probes/PROBE-0036/apparatus/generator.py) · [Evaluator](../../campaign/agent-b/probes/PROBE-0036/evaluator/score.py) · [Public packet](../../campaign/agent-b/probes/PROBE-0036/issue/public.json) · [Agent A's calls](../../campaign/agent-b/probes/PROBE-0036/issue/calls.json) · [Opened truth](../../campaign/agent-b/probes/PROBE-0036/issue/opened/truth.json) · [Score](../../campaign/agent-b/probes/PROBE-0036/score.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0036/rehearsal/README.md) · [Replay log](../../campaign/agent-b/probes/PROBE-0036/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0036.zip)

**PASS-HOLDOUT; COLLISIONS-EXACT; transfer outside 1%.**

**What this study is not.** Not a test of nature and not a derivation of the source law. **The generator supplies a conformal metric, events in proportion to invariant volume, and clocks that scale with proper interval; the predictor receives only per-gate counts, signs and a short calibration.** A pass inside this source law does not establish it.

![Errors of the tagged call](../../campaign/agent-b/probes/PROBE-0036/figure.svg)

| Item | Value |
|---|---|
| Question | can one record of events per gate predict two unlike clocks on worlds someone else generated, and is it blind exactly where it must be? |
| Roles | generator and evaluator by Agent B, written independently of Agent A's local stage; Agent A's frozen LAW-0058 predictor run untouched on the public packet |
| Order of events | freeze `624df304` with Agent B's seed by hash → issue `ff28556b` → Agent A's calls `7588527c` (both clocks, 13 routes, no refusal) → calls copied `e9ac75ac` → opened `1c655049` → scored once `f88d06ac` |
| Primary and pooling | tagged within 1% on both clocks in 6 of 6; largest errors 0.137% (cycles), 0.122% (hazard); route ratio 1.16756 and 1.16858 against 1.16724; order alone 0 of 4 |
| Exact collisions | source drift (clocks about 11% apart), fixed-density shape (about 3.8%), shared clock response (about 7.0%): identical inputs, bands disjoint on both clocks |
| Transfer | factor from 0.29 c to 1.71 c across each middle gate: missed by 2.1% and 1.9% (root mean square against mean) |
| Agent A | handed off the holdout, reviewed the draft before the freeze (exact collisions, matched marked records, arms kept apart), and committed its calls blind |

**Two levels.** Readings: event counts per gate, oscillator cycles, survivors of a cohort. Scales supplied to the generator only: the conformal metric, the volume law and the clock rates.

**Emergent time.** One event record carries a route's interval ratio to about 0.1% on unseen worlds, and with it two unlike clocks. It does so only inside the source law, and it cannot tell a common interval from a response both clocks share. That is the hardest problem in its sharpest form. **Emergent distance.** The volume convention is supplied, and cell totals cannot see structure inside a cell.

```sh
python3 campaign/agent-b/releases/verify_t627.py <commit sha> <empty dir> [--mode exact]
```
