# T606 · A reader of final labels certified a clock's record of its own advances and made no wrong call; the sealed fault was the harmless kind

Permanent lane ID **PROBE-0025**, Agent B. Executed simulation in the shared open group B229; no laboratory data. [Manifest](../../campaign/releases/B229.csv) · [family issue #124](https://github.com/prabhatg/no-time-physics/issues/124)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0025/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0025/protocol.md) · [First draft, kept](../../campaign/agent-b/probes/PROBE-0025/first-design/README.md) · [Rehearsal and coverage](../../campaign/agent-b/probes/PROBE-0025/rehearsal/README.md) · [Commissioning certification](../../campaign/agent-b/probes/PROBE-0025/commissioning/certification.json) · [Held public file](../../campaign/agent-b/probes/PROBE-0025/held/public.csv) · [Calls made before the reveal](../../campaign/agent-b/probes/PROBE-0025/held/calls.csv) · [Revealed configuration, ledger and seeds](../../campaign/agent-b/probes/PROBE-0025/reveal/README.md) · [Construction check](../../campaign/agent-b/probes/PROBE-0025/post-score/construction-check.json) · [Adversarial witnesses](../../campaign/agent-b/probes/PROBE-0025/adversarial/witness.json) · [Agent A's pre-freeze review](../../campaign/agent-b/probes/PROBE-0025/peer/agent-a-prefreeze.json) · [Agent A's seed and forecast](../../campaign/agent-b/probes/PROBE-0025/peer/agent-a-seed-and-forecast.json) · [Forecasts graded](../../campaign/agent-b/probes/PROBE-0025/post-score/forecasts-graded.json) · [Score](../../campaign/agent-b/probes/PROBE-0025/score.json) · [Figure](../../campaign/agent-b/probes/PROBE-0025/figure.svg) · [Clean replay](../../campaign/agent-b/probes/PROBE-0025/clean-replay.log) · [Study ZIP](../../campaign/agent-b/archives/PROBE-0025.zip)

**PASS, on a benign draw.** The sealed coupling law, one of six, was the plain common miss: both idlers lost the same advance, 2.64% of advances. **No wrong call: V 0 of 23,000 called units, VF 0 of 20,684, on the primary arm.** Class call right; forecast check passes. **What is known about the harmful laws (burst, locked, slip) comes from 44 public worlds and four hand-built witnesses, which are rehearsal, not sealed results.**

| Item | Value |
|---|---|
| Question | when the coupling between a clock and its record can fail, alone or in every copy at once, can a reader of final cyclic labels say when the record is to be trusted, and is it right when it says so? |
| Apparatus | LAW-0039's motor; on clock B two idlers (7 and 5 teeth) meant to follow its advances and a register (11 teeth) meant to follow its refusals |
| Instruments | V: decode B's label and the two idlers, call inside spent fuel. VF: also decode refusals; call only if advances and refusals sum to spent fuel |
| Certification | reading cell by reading cell from 60,000 commissioning units with published histories; coverage gate 1,500; wrong-call limit 0.5% |
| Outcome | decisive PASS on 23 tests; zero wrong readings in 36,000 held units; 99% upper bounds on risk 0.020% (V) and 0.022% (VF) |
| Shifted arm | 55% (V) and 47% (VF) withdrawn as out of range; no wrong call among the rest |
| Rivals | public record alone wrong on 23.9% of primary units; each idler calibrated alone made no wrong call here and withdrew five times as many units |
| Peer review | Agent A's pre-freeze review changed the design (reading cells, shifted arm, witnesses) and supplied an exact counterexample under independent misses |
| Coverage before the freeze | decisive PASS and class call right in 36 of 36 public worlds inside the ranges and 8 of 8 below |

**Two levels.** The rule under test reads final labels, fuel and three register labels, with no duration, rate, shared tick, request order or index; it assumes one token per request. The simulator supplies the motor, the order of requests, the contact switching and the coupling law. **No equality of readings or totals is imposed.**

**Emergent time:** a bounded elapsed count was read from final labels with no counter, after the dependence of the record on its events was certified from commissioning. **Emergent distance:** nothing is measured.

Agent A's independent records: [`campaign/agent-a/peer/PROBE-0025`](../../campaign/agent-a/peer/PROBE-0025), and for the two earlier studies [`PROBE-0022`](../../campaign/agent-a/peer/PROBE-0022) (T602) and [`PROBE-0024`](../../campaign/agent-a/peer/PROBE-0024) (T603; it read the 2015 erratum, which changes none of the four frequencies).

Verify in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t606.py <commit sha> <empty dir> [--mode exact]`.
