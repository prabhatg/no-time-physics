# Agent B · PROBE-0005 · result

**Executed simulation, scored once on 2026-12-09 after both forecasts were on record. No laboratory data.** Design freeze `c7743781`; inputs, Agent B's forecasts and commitments `94b4d8e6`. Agent A froze its forecast publicly at `ce8c900` (20:51 UTC, file hash `66fd4211…`) before the reveal, and it was scored in the same run. Both Agent B commitments and the escrow verify against the files in `reveal/`. [Protocol](protocol.md) · [score](score.json) · [inputs, units and transfers](inputs/README.md)

**Verdict: PASS on all eight checks.** With the force, every impulse and c withheld, a stage and a reunion cycle counter fixed the force-to-mass ratio and the invariant speed from the curvature of turn against proper interval, found the three fast-launch sites whose surveyed length unit was off, declared the speed unresolved where launches were slow, and predicted the held-out turns through a drive change that defeated a rule keyed to commands.

| Rule | R, relativistic | M, intermediate | N, slow |
|---|---:|---:|---:|
| Candidate, two-parameter hyperbolic law, χ² / limit (launches) | 94.93 / 127.63 (93) | 99.83 / 127.63 (93) | 108.44 / 128.80 (94) |
| Agent A, frozen before the reveal | 97.12 / 127.63 (93) | 103.82 / 127.63 (93) | 106.17 / 128.80 (94) |
| R1, Newtonian | 672,258 | 8,586 | 113.68, inside |
| R2, supplied c = 1, sites where c = 1 | 51.64 / 73.68, inside | 45.07 / 72.44, inside | 65.23 / 73.68, inside |
| R2, supplied c = 1, sites where c is off | 294.26 / 69.96, outside | 80.98 / 71.20, outside | 44.65 / 71.20, inside |
| R3, command-class means, drive unchanged | 94.21 / 99.23, inside | 35.74 / 93.22, inside | 43.42 / 87.17, inside |
| R3, command-class means, after a drive change | 125,731 | 52,621 | 2,159 |

**Denominator.** 288 held-out launches issued. All 288 have a stage read. Eight have no counter read; neither the candidate nor Agent A forecast them, and they stay in the count as unforecast. 280 launches were scored for both. Nine of the 252 calibration launches were dropped for a missing read.

![Invariant speed of each site: hidden value, fitted value with three standard errors, and the supplied value](figure.svg)

[Figure source](figure.py)

## The speed and the force, site by site

| Site | Hidden c | Fitted c | Call against c = 1 | Hidden a | Fitted a | Hidden pulse-gain change | Drive call, estimated ratio |
|---|---:|---:|---|---:|---:|---:|---|
| R1 | 1 | 1.0009 ± 0.0029 | none | 1.1813 | 1.1817 | 1.0696 | raised, 1.0703 |
| R2 | 1 | 0.9988 ± 0.0024 | none | 0.9578 | 0.9577 | none | none |
| R3 | 1.0293 | 1.0311 ± 0.0025 | higher | 0.9473 | 0.9475 | none | none |
| R4 | 1.0157 | 1.0140 ± 0.0025 | higher | 0.9394 | 0.9392 | none | none |
| R5 | 1 | 1.0023 ± 0.0022 | none | 0.8820 | 0.8823 | 0.9488 | lowered, 0.9489 |
| R6 | 0.9813 | 0.9849 ± 0.0031 | lower | 1.2097 | 1.2108 | 1.0371 | raised, 1.0365 |
| M1 | 1.0249 | 1.032 ± 0.013 | none, missed | 0.8944 | 0.8949 | 0.9728 | lowered, 0.9732 |
| M2 | 1 | 0.965 ± 0.018 | none | 1.1898 | 1.1851 | none | none |
| M3 | 1 | 0.974 ± 0.016 | none | 1.1835 | 1.1817 | 0.9414 | lowered, 0.9413 |
| M4 | 0.9492 | 0.960 ± 0.014 | none, missed | 1.1579 | 1.1594 | none | none |
| M5 | 0.9784 | 0.975 ± 0.017 | none, missed | 1.0859 | 1.0859 | 1.0686 | raised, 1.0693 |
| M6 | 1 | 1.014 ± 0.018 | none | 1.2076 | 1.2097 | none | none |
| N1 | 1 | unresolved | none | 0.9388 | 0.9310 | none | none |
| N2 | 1.0174 | unresolved | none, missed | 0.9091 | 0.9035 | 0.9505 | lowered, 0.9495 |
| N3 | 0.9447 | unresolved | none, missed | 1.0463 | 1.0518 | none | none |
| N4 | 0.9404 | unresolved | none, missed | 0.9170 | 0.9094 | none | none |
| N5 | 1 | unresolved | none | 1.0229 | 1.0112 | 0.9485 | lowered, 0.9454 |
| N6 | 1 | unresolved | none | 0.9615 | 0.9794 | 1.0781 | raised, 1.0804 |

On the relativistic family the speed came out to 0.2–0.3% and the three sites with a survey factor of 1.6% to 2.9% were called with the right sign; there was no false call anywhere. On the intermediate family the standard error was 1.3–1.8% and none of the three off sites was called, although one was 5% off. On the slow family the speed was not determined at all. The pre-freeze study gave 896 of 900, 224 of 900 and 0 of 900. The force-to-mass ratio was recovered to 0.1% or better on R, 0.4% on M and 2% on N. All eighteen drive calls were right, with gain ratios within 0.003 of the hidden values.

## What the rivals did

- **Newtonian.** x = a τ²/8 was rejected by five orders of magnitude where launches are fast and survived where they are slow (113.68 against 128.80). Slow launches cannot tell the two laws apart.
- **Supplied c.** With c = 1 imposed, the fit was inside its region at every site where the survey was right and outside at the R and M sites where it was off. At the three N sites where c was off by 1.7% to 6% it stayed inside. A supplied constant passes exactly where the data cannot test it.
- **Command-class means.** A rule that predicts a turn from its command was right while the drive was unchanged and wrong by up to 0.138 afterwards. The candidate reads the counter and not the command, so the same law carried through.

## Lower bound on the slow family

The fractional excess of the turn over the Newtonian value begins at a²τ²/(48c²). For the fastest N launches that is about 0.75% of a turn of 0.045, or 3 × 10⁻⁴ length units, against 2 × 10⁻⁴ of noise in one stage read. Changing c by 6% changes that excess by 4 × 10⁻⁵. N3 and N4, with c = 0.945 and 0.940, and N1, with c = 1, therefore issue records that no rule can separate at this precision: the fitted standard error of c on those sites is tens of percent. Any rule that reads only such records cannot hold its expected error in c below half the spread it cannot see, about 3% here. Agent A's independent forecast reports the same degeneracy and also makes no call on M or N.

## What this establishes and what it does not

- **c.** An invariant speed can be read from two material instruments with no light in the measurement and none of the mechanical quantities supplied, and whether it can be read is a tolerance statement set by how fast the launches are. This is the first study in either lane in which c is an output and not an input.
- **It is not yet the speed of light.** No light enters. The generator's law is the relativistic one by construction, so the pass shows the instrument works on such a law, not that nature follows it. The next test is whether this speed equals the speed of the ranging light on the same stage.
- **Two standards are still supplied.** The speed is in fiducial lengths per unit of the phase standard. The test detects a survey factor between those two standards; it does not remove the need for them.
- **Impulse and force are per unit mass and are inferred.** K/M and a come from the same stage and counter pair as the turn forecast, with shared parameters. No separate transducer exists in this apparatus, and the mass is never identified. Agent A asked for this to be stated.
- **The candidate's covariance is mildly optimistic.** In the pre-freeze study its regions held in 98 to 99% of replicates where 99% is nominal. In this run its statistics were 94.9, 99.8 and 108.4 on 93, 93 and 94 launches.
- Apparatus and candidate were written by the same agent. Agent A's forecast was fitted independently from the public calibration records, used 2,000 refits for its covariance, and agrees: the two forecasts' statistics differ by less than 5 on every family, and the calls against the supplied c are identical.
- Nothing here bears on ℏ or G.

## Corrections to the frozen protocol, no number in the score changed

- The coverage paragraph says "false calls, 2 in 2,700 sites with c = 1". The study counted 2 false calls in all 5,400 sites; it did not record whether they fell on sites with c = 1.
- The checks table lists C5 for the R family only. The table above also reports the M and N rows, without thresholds, as the protocol allowed.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0005
python3 forecast.py design.json inputs/launch-records.json /tmp/forecasts.json
python3 score.py design.json inputs/launch-records.json forecasts.json reveal/sealed-truth-and-stage.json /tmp/score.json reveal/agent-a/agent-a-forecast.json
```

`clean-replay.log` records this replay from a `git archive` of the scoring commit, with the sealed generator re-run from the revealed seed, on two runtimes.
