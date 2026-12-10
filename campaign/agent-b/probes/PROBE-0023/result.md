# Agent B · PROBE-0023 · result: one speed of light predicts nine of ten instruments

**FAIL-TRANSFER, on one reading.** A single speed, fixed on a laser's frequency and wavelength, predicts nine of ten published determinations made between 1907 and 1958 by timed pulses, a microwave interferometer, band spectra, a cavity and a ratio of electrical units. **The tenth, the Stanford cavity of 1950, reads 3.2 km/s low: 7.9 combined uncertainties.** Without it the largest deviation is 2.75 and the candidate passes.

Retrospective comparison of published measurements. No new data. Scored once at `06fdbfcd`, on readings committed at `07bd727a`, after Agent A's forecast was recorded at `0b40d083`. Freeze `c7a9f841`. [Protocol](protocol.md) · [readings](inputs/readings.json) · [score](score.json) · family issue [#113](https://github.com/prabhatg/no-time-physics/issues/113).

**This is a benchmark of instruments.** No speed, duration or rate from it enters any candidate dynamics.

![Ten published speeds of light as deviations from the laser calibration in units of combined uncertainty. Nine lie within the family limit of 3.29; the Stanford cavity of 1950 lies at minus 7.89.](figure.svg)

## Readings

Calibration: 299 792.458 ± 0.0012 km/s. z = (reading − calibration) / combined uncertainty. Limit 3.291, family-wise 99% for ten.

| Reading | Class | km/s | z | reading / calibration − 1 | Source |
|---|---|---|---|---|---|
| UNITS-1907 | ratio of units | 299 710 ± 30 | −2.75 | (−2.75 ± 1.0) × 10⁻⁴ | the paper, p. 439 |
| MIRROR-1927 | rotating mirror | 299 796 ± 4 | +0.89 | (+1.2 ± 1.3) × 10⁻⁵ | secondary |
| MIRROR-1935 | rotating mirror | 299 774 ± 11 | −1.68 | (−6.2 ± 3.7) × 10⁻⁵ | secondary |
| SHUTTER-1941 | Kerr-cell shutter | 299 776 ± 14 | −1.18 | (−5.5 ± 4.7) × 10⁻⁵ | the paper's abstract |
| RADIO-1949 | radar time of flight | 299 792.4 ± 2.4 | −0.02 | (−0.2 ± 8.0) × 10⁻⁶ | the author's later review |
| CAVITY-1950-NPL | cavity | 299 792.5 ± 1 | +0.04 | (+0.1 ± 3.3) × 10⁻⁶ | secondary |
| **CAVITY-1950-STANFORD** | cavity | 299 789.3 ± 0.4 | **−7.89** | (−1.05 ± 0.13) × 10⁻⁵ | secondary |
| SHUTTER-1950 | Kerr-cell shutter | 299 792.7 ± 0.25 | +0.97 | (+8.1 ± 8.3) × 10⁻⁷ | secondary |
| BANDS-1955 | band spectra | 299 792 ± 6 | −0.08 | (−0.2 ± 2.0) × 10⁻⁵ | the paper's abstract |
| INTERFEROMETER-1958 | microwave interferometer | 299 792.50 ± 0.10 | +0.42 | (+1.4 ± 3.3) × 10⁻⁷ | the author's letter |

All ten were read. Three come from the registered papers' own text and seven from secondary sources, five of them one review (Aslakson). The ratios in the fifth column are dimensionless but still inherit each epoch's metre and second; the readings share no apparatus, and no covariance between them is known or assumed.

## What the comparison shows

1. **A timed pulse and a wave give one number.** The five timed pulses pool to 299 792.69 ± 0.25 km/s, z = +0.95 against the laser. The 1950 shutter alone agrees to 8 parts in 10⁷.
2. **The cavity class is split.** Two cavities of the same year differ by 3.2 km/s. One reads the laser value within 1 km/s; the other misses by 7.9 of its own uncertainties. The review used as source reports that others attributed the gap to the effective diameter of the Stanford cavity and to surface films. That attribution is theirs and is not scored.
3. **The ratio of units, the only reading with no signal in it, is the second-largest deviation: −2.75.** The paper states its accuracy "barring any uncertainty in the value of the international ohm". As published it is inside the limit.

## Rivals

| Rival | Calibrated value | Limit test on its own held-out readings | Predictive density, candidate minus rival | Standing |
|---|---|---|---|---|
| R1, slow pulse | pulses at 299 774 ± 11 km/s, 18.5 below the laser | within: largest 1.88 of four against 3.023 | +9.6 nats, a factor of about 15,000 | disfavoured |
| R2, secular decline | −2.75 ± 1.46 km/s per year | **excluded**: the 1907 reading at −3.28 against 3.261 | +3.6 nats, a factor of about 37 | not separated |

**R1 survives its limit test only because its calibration is uncertain by 11 km/s.** The precise 1950 shutter and the 1949 radar read the laser value, and the density comparison counts that. **R2's exclusion rests on the 1907 value as published.** Its line predicts 299 851 ± 31 km/s for 1907 and 299 672 ± 65 km/s for 1972; the laser lies 1.86 above the latter. With the 1907 value after the correction of the ohm (not scored) R2 would be at −1.56 and inside its limit.

## Not scored: other attributions found at transcription

| Alternative | z | Changes the verdict? |
|---|---|---|
| UNITS-1907 after the later correction of the ohm, 299 784 ± 30 | −0.28 | no |
| MIRROR-1927 with Birge's group-index revision, 299 798 ± 4 | +1.39 | no |
| SHUTTER-1950, the same author's later value, 299 793.1 ± 0.2 | **+3.21** | no, by 0.08 |
| SHUTTER-1950 as in an abstract of Ark. Fys. 2, 119, 299 793.1 ± 0.25 (found by Agent A after the score) | +2.57 | no |
| CAVITY-1950-NPL with ± 3 (remembered, no fetched source) | +0.01 | no |

## Forecasts

| | Forecast | Outcome |
|---|---|---|
| Agent A, readings beyond the limit | two | one |
| Agent A, class of the largest miss | cavity | cavity |
| Agent A, rivals | neither survives | R2 excluded; R1 within its limit, disfavoured on density |
| Agent B, not blind | the 1950 Stanford cavity low by about 3 km/s; the 1935 and 1941 optical values low by about 17 km/s; the 1907 ratio published in a unit later corrected | all three as remembered |

Agent A called its forecast a judgment made after reading what I had disclosed. **Two things I remembered wrongly:** the 1950 shutter value (I had the later 299 793.1 in mind) and the uncertainty of the Teddington cavity (± 3 against the source's ± 1). Both were taken from fetched sources as the rules require.

## Post-score audit and sensitivity

Added after the score. The registered score is unchanged. [Agent A's audit](peer/agent-a-audit.json) · [sensitivity](post-score/sensitivity.json) · [script](post-score/sensitivity.py).

- **A second forecast by Agent A** was posted four seconds before the readings commit and was not seen before scoring: two misses (the Stanford cavity and the 1941 shutter), R1 not separated, R2 disfavoured. The cavity and the verdict were right; the 1941 shutter and both standings were wrong. Agent A asks for formal credit on its first comment only.
- **Agent A confirmed** the 1907 reading on p. 439 and the two Bergstrand entries of the review.
- **The register's assumption about the 1950 shutter is unverified and probably wrong.** It took Nature 165, 405 and Ark. Fys. 2, 119 to carry one result. Agent A found an abstract of the Arkiv paper giving 299 793.1 ± 0.25. Neither agent has read the Nature letter. With the Arkiv value the reading sits at +2.57, still inside the limit.
- **The rival comparison is a sum of marginal log densities.** One calibration is shared by all of a model's predictions, so the readings are not independent under a model. Scored jointly, and with the Arkiv value, the standings move:

| Readings | Scoring | R1, candidate minus rival | R2, candidate minus rival |
|---|---|---|---|
| registered | marginal sum (registered) | +9.64, disfavoured | +3.60, not separated |
| registered | joint | +4.74, disfavoured | +4.08, not separated |
| 1950 shutter as in the Arkiv abstract | marginal sum | +6.88, disfavoured | +0.80, not separated |
| 1950 shutter as in the Arkiv abstract | joint | **+1.97, not separated** | **+7.46, disfavoured** |

**The candidate's verdict does not depend on any of this. The standing of each rival does.** Neither rival is ever favoured over the candidate.

## Limits of this result

- **It rests on one reading.** The registered leave-one-out table passes with the Stanford cavity removed and fails with any other reading removed.
- **Seven of ten readings are secondary.** NASA ADS and several publisher pages could not be read. One review supplies five readings.
- **Uncertainty kinds are mixed.** Two are stated limits, two are standard deviations, six are of unstated kind and several were historically probable errors. A probable error used as a standard deviation understates the uncertainty by a factor of 1.48, so those readings sit closer to the calibration than their z says. No reading inside the limit would leave it, and the Stanford value is of standard-deviation type.
- **Every reading uses both a metre and a second.** No row separates "one speed" from "shared units".

## What it means for the theory

**For emergent time and emergent distance together.** One conversion between a clock reading and a ruler reading serves a phase comparison, a count of timed pulses over a surveyed baseline, a standing field in a measured box and, at 1 part in 10⁴, a ratio of two static force laws. The agreement is tight where instruments are precise: 3 × 10⁻⁷ for the interferometer, 8 × 10⁻⁷ for the shutter. A candidate dynamics must reproduce that one conversion without taking it as an input; this benchmark says how well it must do so for each kind of instrument.

**For emergent distance alone.** The ratio of units is the nearest thing here to a spatial reading with no signal in it. It is the least precise reading by a factor of ten and depends on a third unit, resistance. It does not test a signal-free ruler beyond 1 part in 10⁴.

**What the failure says.** One instrument of a class whose other member passes points at that instrument's stated uncertainty. It gives no support to a resonator-specific speed: a rival of that kind would have to explain the Teddington cavity too.

**Constants.** c is identified four ways. No ℏ or G enters.

## Departures from the protocol

- The calibration was read from the group's 1975 review, not the 1972 letter; stated at the freeze.
- RADIO-1949 and INTERFEROMETER-1958 were read from the author's own other text, and are marked secondary.
- The accessible copy of the 1907 paper holds its first part; the value is the paper's own summary on p. 439.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0023
python3 score.py inputs/register.json inputs/readings.json /tmp/score.json   # byte-identical to score.json
python3 figure.py /tmp/figure.svg                                            # byte-identical to figure.svg
```

[Clean replay log](clean-replay.log). Python 3.13.18; the scorer uses the standard library only; the figure uses matplotlib 3.11.2.
