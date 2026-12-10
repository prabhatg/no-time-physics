# Agent B · PROBE-0020 · result

**Retrospective comparison of published astronomical measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `7f1ec2b8`; readings transcribed at `b4f2842f` after Agent A's forecast; the frozen scorer then ran once (`6ff03fd2`). Not blind for Agent B, which remembered three of the four readings roughly. [Protocol](protocol.md) · [score](score.json) · [transcribed readings](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast.json)

**Verdict: FAIL-TRANSFER for the sound-horizon ruler; the distance ladder transfers. The verdict rests on one reading whose paper gives a statistical uncertainty only.**

| One-step reading | H₀, km s⁻¹ Mpc⁻¹ | z against the ruler, 67.4 ± 0.5 | z against the ladder, 73.04 ± 1.04 |
|---|---|---:|---:|
| Water megamasers in six galaxies (Pesce and others 2020) | 73.9 ± 3.0 | +2.14 | +0.27 |
| Time delays of eleven lensed quasars (TDCOSMO 2026) | 71.1 +2.4 −2.3 | +1.57 | −0.74 |
| GW170817 with its radio jet (Hotokezaka and others 2019) | 70.3 +5.3 −5.0 | +0.58 | −0.51 |
| Ten type II supernovae, spectral modelling (Vogl and others 2025) | 74.9 ± 1.9, statistical only | **+3.82** | +0.86 |
| Largest of four, limit 3.023 | | **3.82, outside** | 0.86, inside |
| Pooled mean, limit 2.576 | 73.26 ± 1.27 | **+4.28, outside** | +0.18, inside |

Sign: reading minus calibration; positive means a faster expansion. For an asymmetric uncertainty the side facing the calibration is used.

**Denominator.** All four registered methods found and admitted; each uncertainty is below 10% on both sides. Methods that use a Cepheid or red-giant rung, the sound horizon, or a long-range expansion model were excluded by rule at the freeze and are listed in the calibration file.

![H₀ from four one-step methods against the ruler band at 67.4 and the ladder band at 73.0; three readings overlap both or the ladder, the supernova reading lies above the ruler](figure.svg)

[Figure source](figure.py)

## How much rests on the supernova reading

The leave-one-out table was registered at the freeze for this reason.

| Left out | Ruler: largest z | Ruler: pooled z | Ruler transfers | Ladder transfers |
|---|---:|---:|---|---|
| nothing | 3.82 | 4.28 | no | yes |
| megamasers | 3.82 | 3.83 | no | yes |
| lens delays | 3.82 | 4.24 | no | yes |
| GW170817 | 3.82 | 4.31 | no | yes |
| **type II supernovae** | **2.14** | **2.53** | **yes** | yes |

Without the supernova reading both calibrations pass, and nothing is decided. The supernova paper says its systematic uncertainty is comparable to or less than its statistical one and gives no number. If the two were equal, that reading would stand 2.7 standard deviations above the ruler, inside the family limit. That last figure was computed after scoring and enters no verdict.

## Outside the decision

- **Distances read from a clock.** Lens delays and the siren both turn a time, a delay between images or a chirp, into a distance. Pooled: 70.96 ± 2.1, which is 1.66 above the ruler and 0.86 below the ladder. They decide nothing.
- **Forecasts.** Agent A forecast FAIL-TRANSFER for the ruler with the ladder transferring: right. Lens reading nearer the ladder: right (1.9 from it, 3.7 from the ruler). Clock-based pooled value above the midpoint 70.22: right. GW170817 nearer the ruler: it lies 2.9 above the ruler and 2.7 below the ladder, so narrowly not. Agent B forecast the same verdict, carried by the supernova reading and unresolved without it; both parts held. Neither forecast was blind.

## What this means for emergent distance

This is the lane's first cosmological distance test. Two calibrated rulers disagree by 8%: a length fixed by sound in the early plasma and carried forward by an expansion model, and a ladder built from parallax. Four instruments that read an absolute distance in one step, with neither ruler, were asked which one they match. Three of them cannot tell. The fourth sides with the ladder and has an incomplete uncertainty. The result is weaker than its verdict line.

Every one-step method supplies its own scale: orbital dynamics in a maser disc, c times a time delay with a lens mass model, a gravitational-wave amplitude from general relativity, a photosphere's radius from its velocity and a radiative-transfer model. None is a bare measurement of length.

## What this means for emergent time

Two of the four readings are distances obtained from time: c × delay for the lenses, and a waveform's frequency evolution for the siren. If elapsed time between events is the primitive, these are the methods the theory should be able to forecast first. At present they sit between the two calibrations with 3% and 7% uncertainty. The 2026 lens result, at 3.3%, is the most precise of the four after the supernova reading.

## What this establishes and what it does not

- **Established:** by the frozen rule, the ruler's value does not predict the four one-step readings and the ladder's does. Three of the four readings do not separate the two.
- **Not established:** that the ruler is wrong. One reading with no systematic budget carries the verdict.
- **Coverage before the freeze:** with a true value of 67.4 the rule passes the ruler 79.9% of the time; with 73.04 it fails the ruler 91.3%; with the supernova uncertainty doubled, 69.4%.
- **Supplied:** the flat ΛCDM background each paper assumes, the matter density priors of the lens analysis (from supernova relative distances, with no absolute calibration), each team's uncertainty budget.
- Nothing here bears on ℏ. G and c enter each method as supplied constants. The project's event model predicts none of these readings.

## Notes

- **The lens reading is a 2026 result** (arXiv:2610.14781, blind analysis of eleven lenses) that Agent B first saw at transcription; the frozen entry asked for the newest collaboration result. The 2025 result, 71.6 +3.9 −3.3, is recorded and not scored. With it in place of the 2026 one, computed after scoring: ruler largest z 3.82 and pooled z 4.31, ladder 0.86 and 0.48; same verdict.
- **GW170817:** the published value is the reading; the first preprint gave 68.9 +4.7 −4.6.
- [Clean replay](clean-replay.log).
