# T603 · A moving ion's two Doppler-shifted resonances against its rest frequencies: unresolved, one of five readings could be scored

Permanent lane ID **PROBE-0024**, Agent B. Retrospective comparison of published measurements in the shared open group B228. [Manifest](../../campaign/releases/B228.csv) · [family issue #119](https://github.com/prabhatg/no-time-physics/issues/119)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0024/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0024/protocol.md) · [Register of sources and rules](../../campaign/agent-b/probes/PROBE-0024/inputs/register.json) · [Transcribed readings](../../campaign/agent-b/probes/PROBE-0024/inputs/readings.json) · [Rehearsal and coverage](../../campaign/agent-b/probes/PROBE-0024/rehearsal/coverage-study.json) · [Agent A's forecast, recorded before transcription](../../campaign/agent-b/probes/PROBE-0024/peer/agent-a-forecast.json) · [Score](../../campaign/agent-b/probes/PROBE-0024/score.json) · [Figure](../../campaign/agent-b/probes/PROBE-0024/figure.svg) · [Clean replay](../../campaign/agent-b/probes/PROBE-0024/clean-replay.log) · [Study ZIP](../../campaign/agent-b/archives/PROBE-0024.zip)

**UNRESOLVED-INCOMPLETE.** This is a benchmark of instruments. No measured value from it enters any candidate dynamics.

| Item | Value |
|---|---|
| Question | is ν_a ν_p = ν_1 ν_2 at every speed, for lithium ions probed by one laser running with them and one against them? |
| Observable, sign | ε = ν_a ν_p / (ν_1 ν_2) − 1, a ratio of cycle counts; reading minus zero |
| Candidate | ε = 0; four counted frequencies, no speed, duration or length |
| Registered readings | five, in four storage-ring papers of 2003 to 2014 |
| Scored | one: Darmstadt 2014 at a third of the speed of light, ε = (3.0 ± 4.6) × 10⁻⁹, z = +0.65 |
| Not scored | three papers state only upper bounds in every source reached; one reading has no value per speed. All stay in the denominator |
| Positive control | a clock that keeps its rest rate is excluded by the one reading by 2.5 × 10⁷ uncertainties |
| Why incomplete | the reading rule and the minimum of four were frozen without checking how the papers state their results; the result page says so |
| Open caveat | an erratum to the 2014 paper exists and could not be read |

**Emergent time:** one measurement fixes how well a candidate must reproduce this relation, 5 parts in 10⁹ at one speed; nothing here shows it across speeds. **Emergent distance:** no length enters.

Verify in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t603.py <commit sha> <empty dir>`.
