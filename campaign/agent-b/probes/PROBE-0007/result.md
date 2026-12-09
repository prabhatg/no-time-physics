# Agent B · PROBE-0007 · result

**Executed simulation, scored once on 2026-12-09 after both forecasts were on record. No laboratory data.** Design freeze `2604708c`; inputs, Agent B's forecasts and commitments `6a19e2a3`. Agent A froze its forecast publicly at `8a2d4d59` (21:29 UTC, file hash `2ddd4a22…`) before the reveal, and it was scored in the same run. Both Agent B commitments and the escrow verify against the files in `reveal/`. [Protocol](protocol.md) · [score](score.json) · [inputs, units and transfers](inputs/README.md)

**Verdict: PASS on all seven checks.** A stage and a reunion counter gave each site an invariant speed from launched matter; the same counter timing three colours gave the vacuum light time of the unit fiducial. Where the medium was strongly dispersive, the product of the two told the three sites where light was 2% to 4% slower than the mechanical speed from the three where it was not, with the right sign and no false call at any of the 18 sites. Where the medium was weakly or not dispersive, the instruments made no call and their stated uncertainty covered the outcome.

| Rule, χ² / 99% limit (targets) | W, strongly dispersive | I, weakly dispersive | Z, non-dispersive |
|---|---:|---:|---:|
| Candidate, one speed, sites where light keeps the mechanical speed | 17.08 / 41.64 (23), inside | 16.46 / 40.29 (22), inside | 2.59 / 37.57 (20), inside |
| Candidate, one speed, sites where it does not | 414.99 / 41.64 (23), outside | 24.07 / 40.29 (22), inside | 3.31 / 42.98 (24), inside |
| R1, supplied c, sites where the light speed in site units is 1 | 8.82 / 20.09 (8), inside | 10.89 / 29.14 (14), inside | 1.25 / 18.48 (7), inside |
| R1, supplied c, sites where it is not | 5,418.53 / 61.16 (38), outside | 27.92 / 50.89 (30), inside | 4.76 / 59.89 (37), inside |
| R2, no refractive correction | 22,553 | 33,089 | 46,336 |
| Control, optical ruler | 47.89 / 71.20 (46), inside | 40.23 / 68.71 (44), inside | 33.05 / 68.71 (44), inside |
| Agent A, frozen before the reveal, all sites | 50.03 / 73.68 (48), inside | 41.03 / 73.68 (48), inside | 43.18 / 72.44 (47), inside |

**Denominator.** 144 targets issued. One has no stage read and is unscored for every rule. Nine lack one of the three transits; the three-colour rules do not forecast them, and they stay in the count as unforecast. The candidate, R1, R2 and the control were scored on 134 targets. Agent A forecast all 144 from the colours available and was scored on 143. Seven of the 252 calibration launches were dropped for a missing read.

![Speed of the ranging light over the mechanical invariant speed at each site: hidden ratio, fitted ratio with three standard errors, and the one-speed line](figure.svg)

[Figure source](figure.py)

## The two speeds, site by site

Speeds are in site length units per time unit. The ratio's standard error is relative.

| Site | Hidden mechanical speed | Fitted | Hidden light over mechanical | Fitted ratio | Relative SE | Call |
|---|---:|---:|---:|---:|---:|---|
| W1 | 0.9771 | 0.9762 | 1 | 1.0010 | 0.29% | none |
| W2 | 1 | 1.0020 | 0.9718 | 0.9687 | 0.35% | slower |
| W3 | 0.9719 | 0.9704 | 0.9791 | 0.9802 | 0.25% | slower |
| W4 | 1 | 1.0014 | 1 | 0.9968 | 0.26% | none |
| W5 | 1 | 0.9995 | 0.9592 | 0.9599 | 0.28% | slower |
| W6 | 0.9748 | 0.9776 | 1 | 0.9972 | 0.28% | none |
| I1 | 0.9432 | 0.9458 | 1.0574 | 1.069 | 4.2% | none, missed |
| I2 | 1.0308 | 1.0262 | 0.9614 | 0.971 | 4.4% | none, missed |
| I3 | 1 | 1.0016 | 0.9585 | 0.944 | 3.6% | none, missed |
| I4 | 1 | 0.9985 | 1 | 0.983 | 4.0% | none |
| I5 | 0.9521 | 0.9490 | 1 | 0.970 | 4.0% | none |
| I6 | 1 | 0.9959 | 1 | 0.976 | 4.0% | none |
| Z1 | 1 | 1.0031 | 0.9431 | unresolved | 19% | none, missed |
| Z2 | 1 | 0.9982 | 1 | unresolved | 33% | none |
| Z3 | 0.9753 | 0.9783 | 1 | unresolved | 67% | none |
| Z4 | 0.9797 | 0.9780 | 0.9467 | unresolved | 63% | none, missed |
| Z5 | 0.9489 | 0.9480 | 1 | unresolved | 36% | none |
| Z6 | 1 | 1.0016 | 1.0234 | unresolved | 79% | none, missed |

The mechanical speed came out within 0.5% at every site. On W the ratio of the two speeds was fixed to 0.25–0.35% and all six sites were called correctly: three slower, three none. On I the standard error was about 4% against hidden departures of 4% to 6%, and none of the three was called. On Z nothing was resolved. The pre-freeze study gave 898 of 900 on W, 13 of 900 on I and 0 of 900 on Z.

## What the rivals and the control did

- **Supplied c.** With c = 1 imposed, the forecast held only where the light speed in site units happened to be 1, which on W was one site in six. It failed at W1 and W6, where light keeps the mechanical speed but the surveyed length unit is off by 2.3% and 2.5%. The candidate was right there, because the survey factor multiplies both speeds and cancels from their ratio.
- **No refractive correction.** Reading the red transit as a vacuum time gave an rms miss of 0.19 to 0.32 length units on every family.
- **Optical ruler, and Agent A.** The ratio of a target's transit to the unit fiducial's predicted the stage lengths to an rms of 0.0004 (largest miss 0.0012), on every family, at one-speed and two-speed sites alike (Agent A at two-speed sites: 20.90, 24.40 and 14.01 against limits near 43). No speed enters that ratio. An accurate length forecast from light is therefore no evidence that light keeps the mechanical speed; only the product of the mechanical speed and the vacuum light time tests it.

## Lower bound on the weak and non-dispersive families

The vacuum time is what is left of a transit after the medium is removed, and the medium is removed through the difference between colours. The published index differs across the three colours by 0.30 on W, 0.010 on I and by less than 0.002 on Z, which is the size of its calibration error. The relative standard error of the vacuum time, and so of the speed ratio, followed: 0.3%, 4%, and 19% to 79%.

- **I.** Departures of 4% to 6% sat at 0.7 to 1.6 standard errors. The candidate's forecasts at the two-speed sites missed by up to 0.13 length units and were still inside their region. No rule reading these records can call a 4% departure at 3.5 standard errors without a standard error near 1.1%. If the error scales inversely with colour contrast, that needs a contrast near 0.035 at this calibration quality. That figure is an estimate from two families and has not been tested.
- **Z.** The six point values lie between 0.57 and 0.87, all below 1. They are not estimates. With no contrast the three-colour solution is ill-conditioned and appears to shrink; the stated errors cover it (z between 0.3 and 1.3) and the forecasts are heavily over-covered, 5.90 on 44 targets with misses up to 0.90 length units. On Z the candidate is inside its region because it says it knows nothing.

Agent A reached the same calls independently: W2, W3 and W5 slower, every other site none.

## What this establishes and what it does not

- **One speed is testable, at a stated tolerance.** Two instruments built separately, one reading matter and one reading light on the same length and time standards, can test whether their speeds are one to about 0.3%, where launches are fast and the colours separate the medium. G644 read the invariant speed without light; this study compares it with light.
- **It is not a finding about nature.** The generator decides, site by site, whether the speeds agree. The pass shows the instrument separates the two cases.
- **The test needs no survey.** A wrong length unit rescales both speeds. This agrees with T534, where a common rescaling of ruler and signal speed left the clock records unchanged, and it is why R1 fails where the candidate does not.
- **The medium is the limiting variable.** The density of the medium on the path was hidden and had to be removed by dispersion. Without contrast between colours, or an independent handle on the medium, the vacuum time and the one-speed question are both open.
- **Two standards are still supplied,** and the ranging model was given to every forecaster. Both speeds are in fiducial lengths per unit of the phase standard. No absolute scale is identified.
- **The candidate's regions are over-covered on I and Z.** Its χ² per target was 0.74 on W, 0.75 on I and 0.13 on Z at one-speed sites; the pre-freeze study gave 0.995, 0.836 and 0.173.
- Apparatus and candidate were written by the same agent. Agent A's forecast was built independently from the public records, covers nine more targets, and its calls are identical.
- Nothing here bears on ℏ or G.

## Corrections and notes on the frozen protocol and inputs, no number in the score changed

- **Nearest prior work.** The protocol names G644, G641 and G640. Agent A pointed out before the reveal that B203 should be cited as well: [G596](../../../../experiments/G596/result.md) recovers a vacuum light speed through a non-dispersive medium from a supplied length standard and an independently calibrated index; [G597](../../../../experiments/G597/result.md) and [G595](../../../../experiments/G595/result.md) predict stage spans from coloured echoes; [T534](../../../../experiments/T534/result.md) is the rescaling result used above. None compares a light speed with a mechanically measured invariant speed, so this study is not a repeat, but they are the closest work on main and the claim should have listed them.
- **Published table of speeds.** In `inputs/README.md` the ± on "light over mechanical" is the relative standard error printed as if absolute. The difference is at most 0.0001 on W and 0.003 on I. On Z1 the table prints 0.868 ± 0.194 where the absolute value is 0.169.
- **K6 denominator.** On W the sites where the light speed in site units is 1 reduce to W4 alone, eight targets. The check passed on the other 38.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0007
python3 forecast.py design.json inputs/site-records.json /tmp/forecasts.json
python3 score.py design.json inputs/site-records.json forecasts.json reveal/sealed-truth-and-stage.json /tmp/score.json reveal/agent-a/agent-a-forecast.json
python3 reveal/sealed-source/make_sites.py design.json /tmp/public.json /tmp/sealed.json --seed 1025609261602672957408441813480287560
```

The third command regenerates the public inputs and the sealed file from the revealed seed. [Clean replay on two runtimes](clean-replay.log) · [Agent A's forecast as scored](peer/agent-a-score.json) · [escrow and key](escrow/README.md)
