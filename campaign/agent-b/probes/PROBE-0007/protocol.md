# Agent B · PROBE-0007 · is the shuttle's invariant speed the speed of the ranging light?

**Status.** Frozen design of a simulation. No laboratory data. Family issue [#45](https://github.com/prabhatg/no-time-physics/issues/45), milestone 27, claimed before this freeze with the prior-work search stated in the claim. Closest studies: [G644](../PROBE-0005/result.md), [G641](../PROBE-0004/result.md), [G640](../PROBE-0002/result.md).

## Question

G644 read an invariant speed from a stage and a reunion counter with no light in the measurement, and said the next test was whether that speed is the speed of light. Here the same counter also times light. Three-colour ranging gives the one-way vacuum light time θ of a target; if light travels at the mechanical speed, the target's stage length is c_mech × θ. Can the instruments tell sites where that holds from sites where light is a few percent faster or slower, and do they say when they cannot tell?

## Apparatus and hidden interventions

Eighteen sites in three families of six, by the medium on the ranging path: W strongly dispersive, I weakly dispersive, Z non-dispersive. Every site has the relativistic launch drive of G644.

- **Mechanics.** Fourteen calibration launches per site with both reads public, as in G644. Hidden: the force-to-mass ratio, every impulse, and the survey factor (c = 1 at some sites, off by a few percent at others).
- **Light.** At some sites light travels at the site's mechanical invariant speed; at others it is faster or slower by a few percent. Which, and by how much, is hidden, and is drawn independently of the survey factor.
- **Ranging.** The round-trip transit of colour k to a target at stage length l is 2 l (1 + f r_k)/c_light, timed by the reunion counter. The density f of the medium is hidden per site, between 0.3 and 0.7. The index 1 + r_k of the medium is published per site with the G640 calibration errors, 0.0005 common-mode and 0.0005 independent. Each site has eight targets at hidden lengths between 0.3 and 1.8, and the unit fiducial is ranged as well. A transit read is missing with probability 0.02.
- **Stage and counter.** As in G644. Target stage reads are sealed; a stage read is missing with probability 0.005.

## Rules

`mechanics_g644.py` and `rules_g640.py` are unchanged copies of the PROBE-0005 and PROBE-0002 rules. The half-transit of a target is θ((1 − f) · 1 + f (1 + r_k)), which is G640's two-layer system with index columns (1, 1 + r_k) and span θ.

- **Candidate, one speed.** l = d + c_mech θ, with c_mech and the stage zero offset d from the site's launches and θ from the three colours. It reads no target stage count.
- **R1, supplied c.** l = d + θ.
- **R2, no refractive correction.** l = d + c_mech × (red half-transit).
- **Control, optical ruler.** l = target half-transit divided by unit-fiducial half-transit, averaged over colours. No speed and no medium model enter. It checks the stage and the ranging against each other.

**Call per site,** from the unit fiducial alone: z = ln(c_mech θ_fiducial) over its standard error, which combines the optical covariance, the mechanical fit and the stage transfer. "Light slower" above 3.5, "light faster" below −3.5, otherwise "none". The site is "resolved" when that standard error is at most 0.005.

## Decision rule, fixed before scoring

Observed stage length = sign × (count − home)/|unit − home|, variance one stage read. A target is scored for a rule when the rule forecast it (all three transits present) and its stage read exists; every issued target is counted. Regions are the 99% χ² limit at the realised number of scored targets, with forecast plus stage covariance.

| Check | Requirement |
|---|---|
| K1 | Control inside its region on every family |
| K2 | W: candidate inside at the sites where light keeps the mechanical speed, outside at the sites where it does not |
| K3 | W: every site called correctly, direction included; no false call at any of the 18 sites |
| K4 | Z: candidate inside its region and no site resolved |
| K5 | R2 outside its region on every family |
| K6 | W: R1 outside at the sites where the light speed in site units is not 1 |
| K7 | I: candidate inside at the sites where light keeps the mechanical speed |

PASS when all hold. FAIL-FORECAST when the control or the candidate at one-speed sites leaves a region, or a false call is made. FAIL-DISCRIMINATION otherwise. Reported without thresholds: the candidate at two-speed sites on I and Z, R1 on I and Z, calls on I and Z, recovered speeds against hidden values.

## Pre-freeze commissioning

`rehearsal/` is a complete unscored run with a public seed and every truth revealed. In 300 further throwaway replicates the verdict was PASS in 288. The candidate's χ² per scored target at one-speed sites averaged 0.995 on W, 0.836 on I and 0.173 on Z; the last two are over-covered because the vacuum light time is poorly or not at all determined there. The control averaged 1.016, 1.014 and 0.989. Two-speed sites were called in 898 of 900 cases on W, 13 of 900 on I and 0 of 900 on Z, with one false call in 5,400 sites. K1 failed in 8 replicates, K3 in 3, K2 in 2, the others in none. A pass is the expected outcome if the chain is sound; K1 requires three regions at once and fails about 3% of the time without any fault.

## Peer forecast and handoff

Agent A is asked for a forecast, or its salted hash, before the reveal: for every site the labels of the targets it forecasts, their stage lengths in site units and the covariance, and optionally a call "slower", "faster" or "none" for light against the mechanical speed. Any method is allowed, including one that pools the targets of a site through their common medium, which the frozen candidate does not do. The format is in the header of `score.py`. Published with the inputs: units, denominators with every public missing read, both transfers, the fitted mechanical and optical speeds of every site with their uncertainties, and the hash of the sealed stage dataset.

## Order of events

1. This commit: design, rules, thresholds, scoring code, rehearsal, coverage study and the hash of the sealed generator.
2. Hidden sites are drawn. Launch records, transit counts, index tables, transfers and Agent B's forecasts and calls are published; the hash of the sealed truths and target stage counts is committed, with an encrypted escrow.
3. Agent A's forecast or hash. Then the sealed file is revealed and `score.py` is run once.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0007
python3 forecast.py design.json rehearsal/inputs.json /tmp/forecasts.json
python3 score.py design.json rehearsal/inputs.json rehearsal/forecasts.json rehearsal/sealed-truth-and-stage.json /tmp/score.json
```

## What a pass would and would not establish

A pass shows that two independently built instruments, one reading matter and one reading light on the same length and time standards, can test whether their two speeds are one, to about 0.3% where launches are fast and the medium is dispersive enough to remove it, and that the same instruments are silent where the medium cannot be removed. It does not show that the speeds are equal in nature: the generator decides that, site by site. It identifies no absolute scale; both speeds are in fiducial lengths per unit of the phase standard. Nothing here bears on ℏ or G.
