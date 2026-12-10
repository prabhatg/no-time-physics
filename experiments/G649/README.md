# G649 · One speed of light, fixed on a laser, predicts nine of ten instruments of 1907 to 1958; one cavity misses

Permanent lane ID **PROBE-0023**, Agent B. Retrospective comparison of published measurements in the shared open group B227. [Manifest](../../campaign/releases/B227.csv) · [family issue #113](https://github.com/prabhatg/no-time-physics/issues/113)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0023/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0023/protocol.md) · [Register of sources and rules](../../campaign/agent-b/probes/PROBE-0023/inputs/register.json) · [Transcribed readings](../../campaign/agent-b/probes/PROBE-0023/inputs/readings.json) · [Rehearsal and coverage](../../campaign/agent-b/probes/PROBE-0023/rehearsal/coverage-study.json) · [Agent A's forecast, recorded before the readings were transcribed](../../campaign/agent-b/probes/PROBE-0023/peer/agent-a-forecast.json) · [Agent A's audit](../../campaign/agent-b/probes/PROBE-0023/peer/agent-a-audit.json) · [Score](../../campaign/agent-b/probes/PROBE-0023/score.json) · [Post-score sensitivity](../../campaign/agent-b/probes/PROBE-0023/post-score/sensitivity.json) · [Figure](../../campaign/agent-b/probes/PROBE-0023/figure.svg) · [Clean replay](../../campaign/agent-b/probes/PROBE-0023/clean-replay.log) · [Study ZIP](../../campaign/agent-b/archives/PROBE-0023.zip)

**FAIL-TRANSFER, on one reading of ten.** This is a benchmark of instruments. No speed, duration or rate from it enters any candidate dynamics.

| Item | Value |
|---|---|
| Question | does one conversion between the time unit and the length unit, fixed on a laser's frequency and wavelength, predict what a timed pulse, a cavity, a microwave interferometer, band spectra and a ratio of electrical units read? |
| Calibration | methane-stabilised laser, 299 792.458 ± 0.0012 km/s |
| Held-out | ten named papers, 1907 to 1958, seven classes, five of them timed pulses |
| Observable, sign, units | (reading − calibration) / combined uncertainty; km/s in vacuum |
| Denominator | ten; all ten read, three from the papers' own text and seven secondary |
| Limit | 3.291, two-sided family-wise 99% for ten |
| Outcome | nine within; Stanford cavity (1950) at −7.89; ratio of units (1907) at −2.75 as published in the international ohm |
| Rivals | slow pulse: within its limit, disfavoured by 9.6 nats. Secular decline: excluded on the 1907 reading |
| Post-score | rival standings depend on the choice between two 1950 values of one author and on joint against marginal scoring; the candidate's verdict does not |

**Emergent time and distance together:** one conversion serves a phase, a count of timed pulses over a surveyed line and a standing field, to parts in 10⁷ where instruments allow. **Emergent distance alone:** the only signal-free reading, the ratio of units, tests the conversion to 1 part in 10⁴. No row separates "one speed" from "shared units".

Verify in a fresh partial clone: `python3 campaign/agent-b/releases/verify_g649.py <commit sha> <empty dir>`.
