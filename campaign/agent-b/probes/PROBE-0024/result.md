# Agent B · PROBE-0024 · result: unresolved, because only one of five readings could be scored

**UNRESOLVED-INCOMPLETE.** The frozen rules needed four scored readings. Only one paper states a value with an uncertainty in any source I could reach; three state upper bounds, which the rules record and do not score; one was not read. **The one scored reading agrees with the candidate: ε = (3.0 ± 4.6) × 10⁻⁹ at a third of the speed of light, z = 0.65.**

Retrospective comparison of published measurements. No new data. Freeze `9568a652`, Agent A's forecast recorded `5c845161`, readings `662ec7d7`, scored once at `6cd30760`. [Protocol](protocol.md) · [readings](inputs/readings.json) · [score](score.json) · family issue [#119](https://github.com/prabhatg/no-time-physics/issues/119).

**This is a benchmark of instruments.** No measured value from it enters any candidate dynamics.

![The time-dilation coefficient implied by four storage-ring papers. One, Darmstadt 2014, is a value with an uncertainty, 1.3 plus or minus 2.0 in units of ten to the minus eight, consistent with zero. Two Heidelberg papers state only upper bounds of 22 and 8.4. One Darmstadt paper bounds a different term.](figure.svg)

## The five registered readings

ε = ν_a ν_p / (ν_1 ν_2) − 1. Candidate: zero. Limit 3.090.

| Reading | Speed label β | What the reachable sources state | Scored? |
|---|---|---|---|
| ESR-2014 | 0.338 | √(ν_a ν_p / ν_1 ν_2) − 1 = (1.5 ± 2.3) × 10⁻⁹, so **ε = (3.0 ± 4.6) × 10⁻⁹** | yes, z = +0.65 |
| TSR-2003 | 0.064 | "a new limit of 2.2 × 10⁻⁷" on the coefficient; frequency accuracy 1 × 10⁻⁹ | no: bound only |
| TSR-2007-FAST | 0.064 | bound of 8.4 × 10⁻⁸ on the coefficient, as a later paper of the group quotes it; frequency accuracy 2 × 10⁻¹⁰ | no: bound only |
| TSR-2007-SLOW | 0.030 | no value per speed | no: not read |
| ESR-2009 | 0.338 | a bound of 1.2 × 10⁻⁵ on the fourth-order coefficient | no: bound only, on another term |

**Arithmetic check of the scored reading**, from the four frequencies the paper prints: product form 2.949 × 10⁻⁹ with the four uncertainties in quadrature 4.60 × 10⁻⁹; square-root form 1.474 × 10⁻⁹ ± 2.30 × 10⁻⁹, the paper's value.

## What can and cannot be said

- **The positive control is excluded by the one reading.** A clock that kept its rest rate would give ε = β² = 0.114 at this speed; the reading is 2.5 × 10⁷ uncertainties away. The exact excess of a simple no-dilation product is β²/(1 − β²) = 0.129; the registered control uses the leading term, and the conclusion is the same for either.
- **The calibrated rival was not scored.** Its calibration reading is a bound.
- **The coefficient implied by the scored reading** is (1.3 ± 2.0) × 10⁻⁸, the paper's own bound.
- **Nothing here tests whether the relation holds across speeds**, which was the question. One speed was scored.

## Why the study came out incomplete

I froze a rule that a bound is not a reading, and a minimum of four readings, without knowing how these papers state their results. Three of them publish a bound in the abstract and keep the central value, if any, in a text I could not reach. **The design fault is mine: the reading rule should have been fixed after checking how each paper states its result, without reading the values.** The lane already had that rule for other reasons.

Two doctoral theses of the collaboration were found and not used: a thesis is neither the registered paper nor a later paper attributing a value to it.

## Forecasts

| | Forecast | Outcome |
|---|---|---|
| Agent A, readings beyond 3.090 | none | none |
| Agent A, no-dilation control | excluded | excluded |
| Agent A, calibrated rival | not separated | not scored |
| Agent A, scoreable readings | at least four | one |
| Agent B | a pass, with the rival not separated; remembered the order of two results | incomplete |

Both agents expected at least four scoreable readings. Agent A called its forecast informed by the protocol and not blind.

## The comparator, as Agent A asked

Each frequency is a count of cycles against the laboratory reference, so ε is a ratio of cycle ratios and a common scale cancels. The comparator still supplies, for the scored reading:

- **reference transfer:** one laser locked to an iodine line calibrated against a rubidium clock with a frequency comb; the other referenced to a rubidium line;
- **rest frequencies** measured in other experiments;
- **alignment** of both beams with the ion beam to tens of microradians, and the ion beam's divergence;
- **line shape and resonance identification** by double resonance;
- **one correction that uses the speed:** a Gouy-phase shift of 0.44 ± 1.0 MHz per laser, a spatial phase that moving ions meet as a frequency shift. No other correction named in the fetched text uses a speed or a duration.

The speed label from the printed frequencies, (ν_p − ν_a)/(ν_p + ν_a), is 0.33836. The two rest lines differ by 3.6 parts in 10⁵, so this is a label, not an identity.

## Open caveat

An erratum to the 2014 paper exists (Phys. Rev. Lett. 114, 239902, 2015). Its text could not be reached. The reading is the arXiv version's. If the erratum changes the value, this reading changes.

## What it means for the theory

**For emergent time.** One measurement shows that a clock moving at a third of the speed of light and clocks at rest, compared through exchanged light, satisfy one relation among counts to 5 parts in 10⁹. That is a number a candidate dynamics must reproduce without a speed as input. This study does not establish that the relation holds across speeds.

**For emergent distance.** No length enters.

**Constants.** No ℏ or G. c appears only in the label β and in the control.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0024
python3 score.py inputs/register.json inputs/readings.json /tmp/score.json   # byte-identical to score.json
python3 figure.py /tmp/figure.svg                                            # byte-identical to figure.svg
```

[Clean replay log](clean-replay.log).
