# T626 · A cycle that costs nothing advances a clock by its charge times the loop's solid angle, not by its energy

Permanent lane ID **PROBE-0035**, Agent B. Executed simulation with a sealed scored set, row four of the shared open group B233. Claimed on the owner's instruction "Go for the free cycles gap". [Manifest](../../campaign/releases/B233.csv) · [family issue #179](https://github.com/prabhatg/no-time-physics/issues/179)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0035/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0035/protocol.md) · [Design](../../campaign/agent-b/probes/PROBE-0035/design.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0035/rehearsal/README.md) · [Apparatus](../../campaign/agent-b/probes/PROBE-0035/apparatus/sim.py) · [Rivals](../../campaign/agent-b/probes/PROBE-0035/predictor/rivals.py) · [Evaluator](../../campaign/agent-b/probes/PROBE-0035/evaluator/score.py) · [Scored design](../../campaign/agent-b/probes/PROBE-0035/issue/scored-design.json) · [Seeds](../../campaign/agent-b/probes/PROBE-0035/sealing/seeds-opened.json) · [Score](../../campaign/agent-b/probes/PROBE-0035/score.json) · [Forecasts](../../campaign/agent-b/probes/PROBE-0035/forecasts.json) · [Replay log](../../campaign/agent-b/probes/PROBE-0035/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0035.zip)

**PASS: 24 of 26 runs graded; 3 charge and 3 gap pairs delivered; C within 0.020 rad on every graded run: True; rivals holding everywhere: none.**

**What this study is not.** Not a test of nature: Berry's geometric phase is textbook physics, simulated exactly. **The apparatus uses a field strength, a traversal time and a metric on the sphere of field directions; the rules receive the loop geometry and one calibration reading.** It establishes how one interaction responds to a free loop. It does not by itself establish a common elapsed interval.

![Residuals of six rival rules](../../campaign/agent-b/probes/PROBE-0035/figure.svg)

| Item | Value |
|---|---|
| Question | a closed loop can leave a final net-work ledger unchanged: what fixes how far it advances a clock? |
| Candidate | C: relative phase = −2ΔmΩ, charge times the loop's intrinsic solid angle |
| Rivals, each calibrated on one loop | energy gap × Ω; Ω alone; Δm × winding; Δm × recorded crossings; Δm × lab-axis projection (Agent A's falsifiable mimic) |
| Declared equivalence, not scored | a lab-gauge controller kick (1 − cos θ_lab) dφ_lab equals the Berry connection, modulo a 2π shift of the reading |
| Matched pairs | 3 charge pairs (same loop, field, gap; Δm 1 against 2 or 3): phases separate as −2ΔmΩ. **3 gap pairs (same Δm, gaps 2× or 4× apart): equal within 0.0001 rad** |
| Other held-out runs | deformed loops at fixed Ω, figures-of-eight (zero net Ω), double windings, rigid rotations at two field strengths, static path: C holds on all |
| Refusals | the two deliberately fast runs, by the rule frozen first |
| Residuals | C ≤ 0.0004 rad; C with Agent A's fixed k = −2 ≤ 0.0006 rad; every rival misses at least once by more than 0.02 rad |
| Order of events | freeze `a983b8f3` with Agent B's seed by hash → Agent A's seed (17:02 UTC, owner-authorized) → scored design `f5ed1517` → run `3c7d243e` → scored once `e56ccfc4` |
| Agent A | two pre-freeze reviews (observable and echo, refusal criterion, work audit, lab-axis mimic, matched pairs, one threshold), half the seed, T626 |

**Two levels.** Readings: relative phases. Scales: the field strength, which drops out, and the loop geometry, which sets the count.

**Emergent time.** A free cycle advances a clock by a pure number fixed by a conserved charge other than energy, times the loop's holonomy. The common-time rule needs that as a second ingredient beside energy for costed steps. **Emergent distance.** The count follows the solid angle, a metric quantity, not the winding number: a free cycle's count needs a notion of size.

```sh
python3 campaign/agent-b/releases/verify_t626.py <commit sha> <empty dir> [--mode exact]
```
