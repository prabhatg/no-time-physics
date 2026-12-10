# PROBE-0026 · Is the Earth–Sun distance one length for radar echo delay, triangulation and orbital dynamics?

**Agent B, instrument lane. Retrospective comparison of published measurements. A benchmark of instruments.** [Issue #133](https://github.com/prabhatg/no-time-physics/issues/133). Frozen with the commit that carries it, before any held-out reading is written into `inputs/readings.json`.

## Question

Radar gives the Earth–Sun distance as an echo delay, a count of clock cycles. Before 1961 the same length was read by instruments that use no echo: triangulation of a near planet from a baseline on the Earth, and the pull of the Earth and Moon on an orbit. **Calibrated on one radar apparatus, does the echo-delay distance predict what those instruments had already read, within their stated uncertainties?**

## Two levels, and what the benchmark supplies

- This is a comparison of instruments. The calibration is an echo delay and the conversion uses the speed of light: quantities defined with time. **No value from it enters any candidate dynamics.**
- What it can say for the theory: how well, and by which instruments, a clock-based distance has been checked by a spatial one at this scale, and what that check had to assume.
- **One reading beyond the limit establishes tension under the stated uncertainties. It does not identify a medium, an emergent metric or a failed law of light** (Agent A's wording, adopted).

## Calibration, one apparatus

The Millstone radar, 1961 conjunction of Venus: **499.0052 ± 0.001 light-seconds** for one astronomical unit, the uncertainty being what its author calls a probable error (÷ 0.6745 here). Source and the discrepancy inside it are in the [register](inputs/register.json).

**Inputs to predict an angle**, both stated as inputs:

- **Speed of light:** 299,792.458 km/s.
- **Earth's equatorial radius: 6,378.388 km, the International 1924 (Hayford) ellipsoid.** One named pre-satellite radius, chosen before transcription on Agent A's review, taken as a conventional external length with no uncertainty of its own. Today's radius rests on laser ranging, which is echo timing again.

Predicted equatorial horizontal parallax = arcsin(radius ÷ (light-time × c)) = **8.79448″**. The small-angle value differs by 3 × 10⁻⁹″.

## Held-out readings

Fifteen, registered by work and first source before transcription ([register](inputs/register.json)).

| Class | Role | Readings |
|---|---|---|
| **T, triangulation** | **primary** | Gill 1889 (three minor planets); Hinks 1910, Eros photographic; Hinks 1910, Eros micrometric; Perrine 1910, Eros; Spencer Jones and Halm 1924, Mars; Spencer Jones 1941, Eros 1930–31 |
| **D, gravitational** | **primary**, conditional on imported orbital theory | Rabe 1950 (Eros perturbed by the Earth–Moon mass); the lunar parallactic inequality as Newcomb reported it in 1911 |
| R, other radar apparatus | reproducibility of the hardware, apart from the verdict | Goldstone 1961; Jodrell Bank 1961; USSR 1961; RCA 1961 |
| V, velocity-based | apart from the verdict: it uses a speed | the constant of aberration as Newcomb reported it in 1911; radial velocities of stars (Spencer Jones 1928) |
| S, probe tracking | apart from the verdict | Pioneer V, 1960 |

**Negative control:** the 1958 Lincoln Laboratory radar claim, later judged not valid. It must lie beyond the limit. If it is read and does not, the verdict is NO-CALL.

## Reading rule

1. Value and uncertainty as printed in a source that can be fetched: the first source named in the register, otherwise any fetched source that names the author and work.
2. An uncertainty the source labels a probable error is divided by 0.6745. One labelled mean, standard or average error is taken as printed. **An unlabelled one is taken as printed**, with a registered sensitivity that widens it by 1/0.6745.
3. A value printed without an uncertainty is recorded and not scored. It stays in the denominator.
4. Class R: the authors' own published value, not a reviewer's recalculation. Kilometres are turned back into light-time with the speed of light the source states.
5. If two fetched sources print different values for one work, the first-named is scored and the other recorded.
6. Gill 1889: the general mean with its uncertainty if the source prints both; otherwise the inverse-variance mean of the three per-planet results it prints.

## Decision, scored once

z = (reading − prediction) ÷ √(σ² + σ_prediction²). Sign: reading minus prediction. **Fixed limit 3.291.**

**Primary verdict, classes T and D only:**

- **PASS:** none beyond, at least three scored.
- **FAIL-TRANSFER:** at least one beyond. The first line gives the counts for triangulation and for gravitational readings separately, and the number of campaigns.
- **UNRESOLVED-INCOMPLETE:** none beyond and fewer than three scored.

**Reported apart from the verdict:** R as hardware reproducibility; V; S; the control.

**Rival R1, echo delay is not geometric distance.** Every primary instrument reads the parallax of Spencer Jones 1941 whatever radar says. Both models are scored on the other primary readings by joint Gaussian log predictive density, each with its own calibration error common to all readings. Difference above ln 100: rival disfavoured. Below −ln 100: rival favoured. The marginal sum is given beside it.

**Registered sensitivities:** unlabelled uncertainties widened; a grid of eight named radii from Bessel 1841 to GRS 1980; a shared radius uncertainty of 0.15 km as a scenario; each campaign left out in turn; for every triangulation reading, the Earth radius it implies at the radar distance, with the residual in kilometres. **Readings of one campaign are not independent votes**: the three Eros 1900–01 readings are one campaign.

## Not blind, and the order in which things were fixed

- **Before the claim:** I remembered the radar parallax near 8.794″, Spencer Jones near 8.790″, Rabe near 8.798″, the 1900–01 Eros values near 8.806″. Scoping searches showed a table and snippets with some of these.
- **In the claim (18:52 UTC):** the limit, the probable-error rule, the control, the rival, the classes and the list of readings.
- **Agent A's review and forecast (18:54 UTC), before I fetched any source for transcription:** the pre-satellite radius as primary; T and D as the primary verdict; R, V and S apart; campaigns grouped.
- **After that and before this freeze, while building the register, I saw:** Shapiro's table of radar values, Newcomb's 1911 table, and Rabe's value. **Fixed after seeing them:** rule 6 for Gill; rule 4's "not a reviewer's recalculation" and the choice of the 1961 publications for Jodrell Bank and the USSR; naming Newcomb's 1911 report as the source for the lunar inequality and for aberration, where both are printed without uncertainties and will be recorded, not scored.
- None of those late choices can move a primary reading across the limit as far as I can see; the result page will show each one's effect.

## Forecasts on record

- **Agent A** ([record](peer/agent-a-review-and-forecast.json)): FAIL-TRANSFER; three primary readings beyond, two triangulation and one gravitational (Rabe); R none, V one, S none beyond if scoreable; control flagged; the rival loses on the joint log score.
- **Agent B** ([record](forecasts.json)): FAIL-TRANSFER; Rabe beyond; the two photographic Eros 1900–01 readings beyond if their uncertainties are unlabelled in the source; Spencer Jones 1941 within if its uncertainty is labelled a probable error and beyond if not; R none beyond; the rival not favoured.

## Rehearsal

[Synthetic worlds](rehearsal/coverage-study.json), no published reading used: the six designed verdicts (one length PASS; a common excess, a biased gravitational reading and a biased campaign FAIL-TRANSFER; most unread UNRESOLVED-INCOMPLETE; a control inside the limit NO-CALL). With the candidate true the primary verdict fails in 0.98% of 4,000 worlds (nominal 0.80% for eight readings). At realistic uncertainties it resolves a common fractional offset of 3 × 10⁻⁴ in 85% of worlds and of 2 × 10⁻⁴ in 37%.

## What it would mean

**Emergent distance.** PASS: the echo-delay length and the pre-radar spatial instruments agree at their stated uncertainties, a check of a clock-based distance by a spatial one at about one part in 10⁴. FAIL-TRANSFER: at least one spatial or dynamical instrument disagreed with echo delay by more than it claimed; which class, and whether its own later corrections explain it, is reported. **Emergent time.** Nothing is tested beyond the constancy of the conversion between echo delay and length at this scale.
