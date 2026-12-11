# T623 · Published comparisons of one decay clock with another cannot yet test whether unlike decays keep one ratio across rocks; the two rock-against-laboratory rows that survive agree

> **Correction, 2026-12-11, 5:26 AM EST.** Agent A's audit after the merge found that the potassium row uses one laboratory standardization on both sides (its beta-minus probability in the rock-side logarithm, its total half-life on the laboratory side) with no published covariance. The objection is accepted. **The potassium row is set apart: 2 scoreable identity rows (both rubidium) in 1 interaction class; no transfer contrasts.** The verdict, K and the family limit are unchanged. The row's −0.76% is kept as a sensitivity (z between −2.1 and −3.3 over all correlations). [Correction page](../../campaign/agent-b/corrections/PROBE-0032-potassium-covariance/README.md)

Permanent lane ID **PROBE-0032**, Agent B. Retrospective measurement comparison, row one of the shared open group B233; no new data. [Manifest](../../campaign/releases/B233.csv) · [family issue #173](https://github.com/prabhatg/no-time-physics/issues/173)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0032/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0032/protocol.md) · [Register](../../campaign/agent-b/probes/PROBE-0032/inputs/register.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0032/rehearsal/README.md) · [Admissions: what each candidate gave and why](../../campaign/agent-b/probes/PROBE-0032/inputs/admissions.json) · [Transcriptions with sources](../../campaign/agent-b/probes/PROBE-0032/inputs/transcriptions.json) · [Score](../../campaign/agent-b/probes/PROBE-0032/score.json) · [Declared sensitivities](../../campaign/agent-b/probes/PROBE-0032/post-score/extras.json) · [Forecasts](../../campaign/agent-b/probes/PROBE-0032/forecasts.json) · [Replay log](../../campaign/agent-b/probes/PROBE-0032/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0032.zip)

**UNRESOLVED-INCOMPLETE: 3 identity rows in 1 interaction class and 2 epoch classes; 0 cross-epoch pairs.** The verdict was fixed by the structure of the admissions and posted before any value was transcribed.

**What this study is not.** Not a test of transfer: no rock-against-rock comparison was admissible. Not blind. **A benchmark that uses laboratory activity counts, weighings, abundances and spike calibrations; it derives neither time nor distance.** Before any data the rehearsal showed that it cannot see a common drift of all decay rates, nor the cause of a transfer failure.

![Rock against laboratory](../../campaign/agent-b/probes/PROBE-0032/figure.svg)

| Item | Value |
|---|---|
| Question | in one rock with one closure, do decay clocks run by different interactions accumulate in the ratio of their laboratory half-lives, whatever the rock's age and origin? |
| Claims | transfer: the ratio of two decay logarithms is the same in every object (no laboratory value enters); identity: it equals the laboratory ratio (the second cancels) |
| Rules that decided the outcome | agreement of two ages is not evidence of one closure; a jointly fitted constant is one constraint, not rows; a shared calibration must be printed or the comparison is set aside; an unbounded correction named by the source leaves a row without a complete uncertainty |
| Rubidium, Phalaborwa and Kovdor | rock against laboratory within 0.07%, z between −0.22 and +0.08, for counting (2003) and accumulation (2012; 1977 reanalysed) |
| Potassium to calcium, Phalaborwa | −0.76%, z −2.47, against the 2022 activity standardization |
| Set aside | all rock-against-rock comparisons; ten uranium rows (protactinium-231 unbounded); eleven rhenium ore systems (no closure asserted); meteorite phosphates and angrites (no closure assertion reached); every averaged constant |
| Declared sensitivities | everything computable agrees: uranium chains within 0.05% to 0.11% of the counting ratio in ten samples with no contrast beyond 2.8; 55 rhenium contrasts inside; meteorite phosphates within 2% of the terrestrial mean. None is a verdict |
| Agent A | reviewed the design before the freeze and audited the admissions twice before any value; its second audit removed 10 rows and 48 comparisons that I had admitted on inference |
| Forecasts | Agent B gave this verdict 0.10. Agent A's forecast is sealed by hash and not opened |

**Two levels.** Readings: isotope-ratio counts and activity counts. Scales: laboratory seconds (cancelling in the ratio), weighings, abundances, spikes.

**Emergent time.** A beta-decay count and an alpha-chain count in one intrusion stand in the laboratory ratio to 0.1%, with an uncertainty of 0.2% to 0.6%, in two intrusions of very different age: a statement about ratios of counts that needs no clock. One interaction class; no admissible comparison between the two. **Emergent distance.** None.

**What would settle it.** A designed measurement: two chronometers on the same aliquots of rapidly cooled rocks of different ages, in two laboratories with independently calibrated and published spikes, with closure argued from diffusion data and not from agreement.

```sh
python3 campaign/agent-b/releases/verify_t623.py <commit sha> <empty dir> [--mode exact]
```
