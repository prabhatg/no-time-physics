# Agent B · PROBE-0018 · does the mass-to-distance ratio read from orbits predict the angular size of a black hole's shadow?

**Status.** Frozen design of a retrospective comparison of published measurements. Family issue [#94](https://github.com/prabhatg/no-time-physics/issues/94), milestone 42, claimed before this freeze with a whole-tree prior-work search stated in the claim. No held-out value is written anywhere in the study. Nearest studies: G430 (precession of S2, same orbit family as one predictor) and G205 (redshift of Sirius B).

## Question

Stars and gas orbit Sgr A* and M87* at thousands to hundreds of thousands of gravitational radii. Their Doppler velocities and angular separations give θ_dyn = GM/(c²D): a squared velocity ratio times an angle. The Event Horizon Telescope images the dark shadow at about five gravitational radii, also an angle.

**Does θ_dyn, with the rule for light paths around a point mass, predict the shadow's angular diameter?**

## Observable, units, sign, denominator

δ = (shadow diameter inferred from the image) / (2√27 θ_dyn) − 1. Dimensionless. Positive: the shadow is larger than a non-rotating point mass of the orbital mass would cast. For a target value t, z = (δ − t) / u, with u the published uncertainty on the side facing t.

## Data

[inputs/calibration.json](inputs/calibration.json).

| Role | Readings |
|---|---|
| Predictors, read | M87*: θ_dyn = 3.62 (+0.60, −0.34) µas from stars, 2.05 (+0.48, −0.16) µas from gas, as printed in the 2019 paper. Sgr A*: the VLTI and Keck stellar orbits as adopted in the 2022 paper |
| Held out, by identifier | EHT-SgrA-VLTI-2022, EHT-SgrA-Keck-2022, EHT-M87-stars-2019 |
| Outside the family, reported | EHT-M87-gas-2019 (the gas-dynamics mass under the same light rule); every per-method value for Sgr A* |

**Missing-record policy:** all three held-out readings must be found; otherwise UNRESOLVED-INCOMPLETE. The four-step reading rule in the input file fixes which printed number is taken.

## Candidate and rivals

| Rule | δ | Does it pass the orbit calibration? |
|---|---:|---|
| Candidate: light paths around a point mass in general relativity, any spin | −0.076 to 0 | yes |
| Rival X: exponential metric, no horizon | +0.046 | yes: identical at the first post-Newtonian order |
| Rival Q: extremal charge-like hair, no spin | −0.230 | yes: changes the precession of S2 by one sixth, inside its 19% uncertainty |
| Marker D: Newtonian dark star | −0.456 | orbits yes; fails the Sun's deflection of light by a factor of two |
| Marker G: the gas-dynamics mass of M87* with the candidate's light rule | band, against the gas prior | it is the other orbit calibration of the same object |

## Decision

[score.py](score.py). The largest |z| of the three held-out readings against the candidate band, set against the two-sided family-wise 99% limit for three, 2.935. The limit holds whatever the correlation; the two Sgr A* readings share one image.

| Verdict | Condition |
|---|---|
| PASS | all three within the limit |
| FAIL-TRANSFER | at least one beyond it |
| UNRESOLVED-INCOMPLETE | a reading not found |

**Reported beside the verdict, not part of it.** Each rival is excluded if any of the three readings lies beyond the same limit from its δ. The gas-dynamics reading against the band.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). Synthetic readings with remembered uncertainty sizes 0.09, 0.10, 0.17.

| True δ | FAIL-TRANSFER |
|---|---:|
| inside the band | 0.3% to 0.4% |
| +0.046, exponential metric | 1.5% |
| −0.230, extremal charge | 14.4% |
| +0.25 | 50.0% |
| −0.35 | 61.2% |
| −0.456, dark star | 93.0% |

**The rule is coarse.** It is silent for a shadow up to about 25% larger or 30% smaller than predicted. In a candidate world it excludes the dark star 93% to 99% of the time, the extremal charge 15% to 42%, the exponential metric 2% to 8%.

## Agent B's forecast, not blind

PASS, every reading within one and a half uncertainties of the band. Dark star excluded by Sgr A*. Extremal charge and exponential metric not excluded. Gas-dynamics mass beyond 2.576 but short of the family limit. Agent B remembers approximate values for all three readings.

## Order of events

1. This freeze. 2. Agent A posts a forecast, or its salted hash. 3. Agent B transcribes the readings from the two papers and commits them. 4. The scorer is run once. 5. Result, peer record, clean replay.

## Supplied, and what a result would mean

Supplied by the experiments: the stellar and gas orbit models; the reference frames of the astrometry; and the step from the bright ring in the image to the shadow, which the telescope papers calibrate with simulations of hot gas in the candidate's own metric. That last step is not independent of the candidate. Rival δ values scale the shadow by the critical impact parameter and do not re-simulate the gas.

**For emergent distance.** Both sides are angles. A stellar-dynamics mass scales with the assumed distance, so θ_dyn does not depend on it, and the shadow is measured as an angle. The test therefore needs no distance calibration at all: it asks whether one angular scale, set by velocities, fixes another four to five decades closer in. A PASS says the 1/r potential read from orbits continues inward to where light circles, within about a quarter.

**For emergent time.** The velocities come from Doppler shifts, which are frequency ratios, and orbital periods. The shadow uses no clock. A PASS ties a scale read from frequency ratios far out to a purely geometric scale close in.

**Constants.** GM/c² enters only divided by D. Neither G nor c is identified separately, ħ not at all. The project's event model predicts none of these readings.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0018
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json     # after transcription
cd rehearsal && python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```

Standard library only.
