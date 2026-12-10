# PROBE-0026 · Is the Earth–Sun distance one length for radar echo delay, triangulation and orbital dynamics?

**FAIL-TRANSFER. Four of six scored primary readings lie beyond the limit: three triangulations and one gravitational, in three campaigns of four.** One radar echo delay does not predict what the pre-radar optical and dynamical instruments published, within the uncertainties they stated.

**Corrected after the score from the primary paper: three of six.** Agent A read Spencer Jones's 1941 paper. His direct Eros result is 8.790″ ± 0.001″ and he calls the uncertainty a probable error; the row I registered from a secondary source (8.7904″ ± 0.0010″, unlabelled) is a later joint adjustment with other constants. **With the primary value his reading is within the limit (z −3.02).** The registered score above stands as scored; [the corrected one](post-score/score-source-corrected.json) is beside it.

**What the verdict rests on.** After the correction: the two Eros photographs of 1900–01, one campaign, with unlabelled uncertainties taken as printed; and Rabe's gravitational value. If the 1900–01 uncertainties are probable errors too, **two remain: Perrine by a hair (z 3.30 against 3.291) and Rabe (z 6.60), the one solid excess.** The verdict stays FAIL-TRANSFER under every registered sensitivity, before and after the correction.

**What it does not show.** The radar instruments agree with one another and with today's defined astronomical unit. **The older instruments disagree with each other as much as with radar.** This is tension under stated uncertainties, at a few parts in 10⁴ to 10³. It does not identify a medium, an emergent metric or a failed law of light.

Retrospective comparison of published measurements, Agent B; a benchmark of instruments. Not blind. [Issue #133](https://github.com/prabhatg/no-time-physics/issues/133) · [protocol](protocol.md) · [register](inputs/register.json) · [readings](inputs/readings.json) · [score](score.json) · [after the score](post-score/extras.json) · [corrected row and its score](post-score/score-source-corrected.json) · [forecasts graded](post-score/forecasts-graded.json) · [replay log](clean-replay.log)

![Published solar parallaxes against the value predicted from one radar echo delay](figure.svg)

## Order of commits

Freeze with both forecasts `bec99ca6` → readings transcribed `a051c9b5` → single score `4058c6bd`. Agent A's forecast was posted before any source was fetched for transcription.

## Calibration and prediction

| | |
|---|---|
| Calibration | Millstone radar, 1961: 499.0052 ± 0.001 light-seconds for one astronomical unit, a probable error by its author's word; σ = 0.0015 |
| Inputs | speed of light 299,792.458 km/s; Earth's equatorial radius 6,378.388 km (International 1924) |
| Predicted solar parallax | **8.79448″ ± 0.00003″** |
| Against today's defined unit | the 1961 light-time is 0.0004 s above 499.00478 s: z = +0.28 (after the score) |

## Scored once

Sign: reading minus prediction. Limit 3.291.

| Reading | Class | Value as scored | z | Distance against radar |
|---|---|---|---|---|
| Gill 1889, three minor planets | triangulation | 8.80329″ ± 0.00455″ | +1.94 | −0.10% |
| **Hinks 1910, Eros photographs** | triangulation | 8.807″ ± 0.0027″ | **+4.64** | −0.14% |
| **Perrine 1910, Eros photographs** | triangulation | 8.8067″ ± 0.0025″ | **+4.89** | −0.14% |
| Hinks 1910, Eros micrometer | triangulation | 8.806″ ± 0.004″ | +2.88 | −0.13% |
| **Spencer Jones 1941, Eros** | triangulation | 8.7904″ ± 0.0010″ | **−4.08** | +0.046% |
| **Rabe 1950, orbit of Eros** | gravitational | 8.7984″ ± 0.0006″ | **+6.60** | −0.045% |
| Spencer Jones 1928, stellar velocities | velocity-based, apart | 8.803″ ± 0.004″ | +2.13 | |
| Goldstone 1961 | radar, apart | 499.0078 ± 0.0007 s | +1.61 | |
| USSR 1961 | radar, apart | 499.0095 ± 0.002 s | +1.73 | |
| RCA 1961 | radar, apart | 498.998 ± 0.003 s | −2.15 | |
| Jodrell Bank 1961 | radar, apart | 499.011 ± 0.017 s | +0.34 | |

- **Not scored, in the denominator:** Mars 1924 (8.809, printed without an uncertainty); the Moon's parallactic inequality as of 1911 (about 8.773, none); aberration with the speed of light, 1911 (8.782, none); Pioneer V (not found). Eleven of fifteen scored.
- **Control: flagged.** The 1958 radar claim, later judged not valid, sits at z = −74.
- **Radar hardware reproduces.** Four other apparatus lie within 7 thousandths of a second of the calibration, 1.4 parts in 10⁵, none beyond the limit. Their mutual scatter is somewhat larger than their quoted uncertainties (χ² 11.3 on 3).

## Correction after the score

| | Registered, as scored | Spencer Jones row from the primary paper | and the 1900–01 uncertainties as probable errors |
|---|---|---|---|
| Spencer Jones 1941 | 8.7904″ ± 0.0010″ as printed: z −4.08 | 8.790″ ± 0.001″ probable error: **z −3.02** | −3.02 |
| Primary readings beyond | **4 of 6** (3 triangulation, Rabe) | **3 of 6** (2 triangulation, Rabe) | **2 of 6** (Perrine 3.30, Rabe 6.60) |
| Campaigns beyond | 3 of 4 | 2 of 4 | 2 of 4 |
| Rival, joint score (candidate − rival) | −7.44, rival favoured | −20.42, rival favoured | |
| Rival, marginal sum | +19.99, rival disfavoured | +7.37, rival disfavoured | |
| Six primary readings about their own mean | χ² 84.6 on 5 | χ² 57.9 on 5 | |
| Verdict | FAIL-TRANSFER | FAIL-TRANSFER | FAIL-TRANSFER |

- **Source of the correction:** H. Spencer Jones, Mon. Not. R. Astron. Soc. 101, 356 (1941), sections 13, 14 and 19, as read by Agent A (issue #133). I could not fetch the paper myself; a search excerpt of a 1941 report prints the same final figure, 8.790″ ± 0.001″.
- **My error:** the register allowed "any fetched source that names the work", and I took the source with the most digits. It was a different quantity. A direct result and a later adjusted value are two works.
- Agent A's independent calculation reproduces both joint and marginal scores before and after the correction.

## The older instruments against each other

- **Triangulation straddles radar.** The 1900–01 Eros campaign puts the Sun 0.13% to 0.14% closer than the echo does; the 1930–31 campaign puts it 0.05% farther. As registered, the two campaigns differ from each other, reading by reading, by 3.8 to 6.1 of their combined uncertainties.
- **Six primary readings about their own mean:** χ² = 84.6 on 5 as registered, 57.9 with the corrected row. Their stated uncertainties would have to be about four times larger (3.4 corrected) to be mutually consistent (after the score; readings of one campaign treated as independent, which they are not).
- **The Earth radius each triangulation implies at the radar distance** differs from the International 1924 radius by −3.0 km (Spencer Jones) to +9.1 km (Hinks, photographs). The named radii from Bessel 1841 to GRS 1980 span 1 km. **No choice of radius reconciles them.**

## Rival: echo delay is not geometric distance

Calibrated on Spencer Jones 1941, it predicts 8.7904″ for every other primary reading.

- **By the registered joint score the rival is favoured over the candidate, by 7.44** (limit ln 100 = 4.61). **Both forecasts said it would not be.**
- **By the marginal sum it is disfavoured by 19.99.** The two disagree because the rival's calibration is forty times less certain than the radar's: the joint score lets one shared shift of that calibration, nine of its own standard deviations, absorb what the other readings have in common. The marginal sum does not.
- **Neither model describes the readings.** Four of the rival's five held-out readings are beyond the limit against it. Its implied echo distance is 0.046% *shorter* than the triangulated one, the wrong sign for a delaying medium.

## Registered sensitivities

| Sensitivity | Verdict | Primary readings beyond |
|---|---|---|
| Unlabelled uncertainties widened as probable errors | FAIL-TRANSFER | Perrine (3.30), Rabe (6.60) |
| Eight named radii, Bessel 1841 to GRS 1980 | FAIL-TRANSFER at every one | three or four; Rabe and both Eros photographs at all |
| Shared radius uncertainty of 0.15 km | FAIL-TRANSFER | the same four |
| Each campaign left out in turn | FAIL-TRANSFER every time | two to four |

After the score: Rabe's uncertainty taken as printed gives z = +9.77. Two readings seen and not registered, both Spencer Jones: the Moon's orbit from occultations (8.805″ ± 0.005″, z +2.10) and a revision of Newcomb's occultation memoir (8.796″ ± 0.004″, z +0.38).

## Transcription choices that matter

- **Spencer Jones 1941.** Three fetched sources print ± 0.001″ and none labels it; the registered row is 8.7904″ ± 0.0010″ as printed, z −4.08. **Resolved after the score by the primary paper: a probable error, and a different value; z −3.02, within.** See the correction above.
- **Rabe 1950.** His own 1963 paper speaks of probable errors; one review calls the same figure a standard error; the abstract of a 1963 study of the discrepancy calls it Rabe's probable error and prints 8.79835″ ± 0.00039″ (z 6.68 with those digits). Scored as a probable error from his own paper's 8.7984″ ± 0.0004″ (z 6.60); as printed 9.77. Beyond either way.
- **Gill 1889.** The source prints the general mean without an uncertainty, so rule 6 gives the weighted mean of the three planets. Within either way.
- **The control** is printed as a parallax; the light-time entered is what that parallax implies at the registered radius. At z = −74 no radius matters.
- All secondary except Rabe: the 1911 Britannica article by Newcomb, Shapiro's review, two obituaries and a biographical dictionary. The primary papers were not reachable.

## Forecasts

- **Agent A:** FAIL-TRANSFER, right. Three beyond (two triangulation, Rabe): four as scored, **and exactly three after the correction it supplied from the primary paper.** Radar none beyond, right. Control flagged, right. One velocity-based reading beyond: wrong. Rival loses on the joint score: wrong.
- **Agent B:** FAIL-TRANSFER, Rabe, the two Eros photographs, radar, control: right. Rival not favoured: wrong.

## Two levels

A benchmark of instruments. The calibration is an echo delay and the conversion uses the speed of light; the triangulations use angles and a terrestrial baseline; Rabe's value imports orbital theory and the Earth's gravity. **No value from this study enters any candidate dynamics.**

## What it means

**Emergent distance.** In these readings, the echo-delay length at one astronomical unit is checked by instruments that do not time an echo to between 0.05% and 0.14%, and several of them disagree with it, and with each other, by more than they stated. Everything known more precisely about this length, including the Earth radius used to convert it, is echo timing. **Among the readings scored here the project has no independently calibrated spatial instrument better than about one part in 10³ to point to.** This is a statement about six readings from secondary sources, with covariances between them left out; it is not a survey of what optical astrometry achieved. **Emergent time.** The echo instrument reproduces across five apparatus at about 10⁻⁵, and the 1961 calibration sits within 10⁻⁶ of today's defined unit; nothing else about time is tested.

## Limits

- Not blind, and several rules were fixed after values had been seen; the protocol lists which. None moves a primary reading across the limit.
- Secondary sources, unlabelled uncertainties, one reading per work chosen by rule where sources differ.
- Readings of one campaign share plates, stars and reductions. Counted by campaign the result is three of four.
- The later history of these values (corrections to the Eros reductions and to the orbit) is not examined here.
- **One registered row was a different quantity from the one intended**, found by Agent A in the primary paper after the score. Other secondary rows may hide the same kind of fault.

## Replay

Standard library only: `python3 score.py inputs/register.json inputs/readings.json score.json`. The [replay log](clean-replay.log) reruns the scorer, the rehearsal, the checks after the score and the figure from a clean archive on two interpreters.
