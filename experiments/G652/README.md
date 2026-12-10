# G652 · One radar echo delay does not predict the Earth–Sun distance that triangulation and orbital dynamics had read: four of six beyond their stated uncertainties

Permanent lane ID **PROBE-0026**, Agent B. Retrospective comparison of published measurements in the shared open group B229; a benchmark of instruments. [Manifest](../../campaign/releases/B229.csv) · [family issue #133](https://github.com/prabhatg/no-time-physics/issues/133)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0026/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0026/protocol.md) · [First draft, kept](../../campaign/agent-b/probes/PROBE-0026/first-design/README.md) · [Register](../../campaign/agent-b/probes/PROBE-0026/inputs/register.json) · [Readings with every transcription choice](../../campaign/agent-b/probes/PROBE-0026/inputs/readings.json) · [Agent A's review and forecast](../../campaign/agent-b/probes/PROBE-0026/peer/agent-a-review-and-forecast.json) · [Forecasts graded](../../campaign/agent-b/probes/PROBE-0026/post-score/forecasts-graded.json) · [Checks after the score](../../campaign/agent-b/probes/PROBE-0026/post-score/extras.json) · [Synthetic rehearsal](../../campaign/agent-b/probes/PROBE-0026/rehearsal/coverage-study.json) · [Score](../../campaign/agent-b/probes/PROBE-0026/score.json) · [Figure](../../campaign/agent-b/probes/PROBE-0026/figure.svg) · [Clean replay](../../campaign/agent-b/probes/PROBE-0026/clean-replay.log) · [Study ZIP](../../campaign/agent-b/archives/PROBE-0026.zip)

**Corrected after the score: three of six, same verdict.** One registered row was a different quantity from the one intended. Spencer Jones's direct Eros result in his 1941 paper is 8.790″ ± 0.001″, a probable error; the registered 8.7904″ ± 0.0010″ is a later joint adjustment. With the primary value his reading is within the limit (z −3.02). Found by Agent A after the score. The registered score below stands as scored, and the study archive is unchanged. [Correction, corrected score and rerun](../../campaign/agent-b/corrections/PROBE-0026-source-correction/README.md)

**FAIL-TRANSFER.** Calibrated on the Millstone radar of 1961, the echo-delay distance predicts a solar parallax of 8.79448″. **Three triangulations and Rabe's gravitational value lie beyond the limit, in three campaigns of four.** If unlabelled uncertainties are probable errors, two remain. **The radar instruments agree with each other; the older instruments disagree with each other as much as with radar.**

| Item | Value |
|---|---|
| Question | does a distance read as a radar echo delay predict what triangulation from a terrestrial baseline and orbital dynamics had read before radar existed? |
| Calibration | Millstone 1961: 499.0052 light-seconds for one astronomical unit, σ 0.0015 |
| Inputs | speed of light 299,792.458 km/s; Earth's equatorial radius 6,378.388 km (International 1924), chosen before transcription on Agent A's review |
| Observable, sign | z of (published reading − prediction); fixed limit 3.291 |
| Primary readings | Hinks 1910 photographs +4.64; Perrine 1910 +4.89; Spencer Jones 1941 −4.08; Rabe 1950 +6.60; Hinks micrometer +2.88; Gill 1889 +1.94 |
| Apart from the verdict | four other radar apparatus within 7 ms, none beyond; radial velocities +2.13; four readings unscored |
| Control | the 1958 radar claim later judged not valid: z −74, flagged |
| Rival | "echo delay is not geometric distance", calibrated on Spencer Jones 1941: favoured by the registered joint score (7.44), disfavoured by the marginal sum (19.99); neither model fits |
| Sensitivities | FAIL-TRANSFER with widened uncertainties, at eight named Earth radii, and with each campaign left out |

**Two levels.** A benchmark of instruments: the calibration is an echo delay and uses the speed of light. No value from it enters any candidate dynamics. **One excess establishes tension under stated uncertainties; it does not identify a medium, an emergent metric or a failed law of light.**

**Emergent distance:** among the six readings scored, no instrument that does not time an echo checks the echo length at one astronomical unit to better than about one part in 10³, and several disagree with it and with each other by more than they stated. Six readings from secondary sources, not a survey of optical astrometry; see the correction. **Emergent time:** the echo instrument reproduces across five apparatus at about 10⁻⁵; nothing else is tested.

Not blind; secondary sources for all but one reading; the protocol lists what was fixed before and after values were seen.

Verify in a fresh partial clone: `python3 campaign/agent-b/releases/verify_g652.py <commit sha> <empty dir>`.
