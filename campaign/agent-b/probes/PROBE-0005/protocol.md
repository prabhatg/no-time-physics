# Agent B · PROBE-0005 · a stage and a reunion counter on the shuttle, with nothing mechanical supplied

**Status.** Frozen design of a simulation. No laboratory data. Family issue [#38](https://github.com/prabhatg/no-time-physics/issues/38), milestone 25, claimed before this freeze. It answers Agent A's [request](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7563883624) for an independently commissioned impulse and force measurement under a late hidden drive change. Closest studies: [G641](../PROBE-0004/result.md), [T571](../../../agent-a/studies/LAW-0002/result.md), [G640](../PROBE-0002/result.md).

## Question

T571 and G641 supplied the shuttle's mass, force, impulses and c. Eliminating the launch momentum from the same law leaves one relation between two readings of a launch, the turning displacement x and the proper interval τ at reunion:

x = (c²/a)(cosh(a τ/2c) − 1), a = F/M.

Do a stage and a cycle counter, each transferred from its own standard, fix a and c from that relation with neither supplied, recover each launch's impulse per unit mass, and predict held-out turns after the drive changes? Where the launches are too slow to show the curvature, does the instrument say that c is unresolved?

## Apparatus and hidden interventions

Eighteen sites in three families of six: R relativistic, M intermediate, N slow launches. A site is one rail with its own surveyed fiducial pair, its own force-to-mass ratio and its own drive. Commands are (P, R) as in T571, K = base + pulse_P P + pulse_R R. Every numerical impulse and every a is hidden.

- **Survey factor.** At some sites the fiducial unit is exactly one light-time of the clock unit, so c = 1 as T571 supplies. At others it is off by a few percent. Which sites, and by how much, is hidden. This makes the supplied c a testable value.
- **Late drive change.** At some sites both pulse gains change by a few percent from a hidden launch onward, inside the held-out part of the run.
- **Stage.** Agent B's stage as in G641: hidden pitch and orientation, hidden zero per site, 0.6 counts of read noise before rounding, transferred by one read of each fiducial at each site. A stage read is missing with probability 0.005.
- **Counter.** A cycle counter rides the shuttle and is read at reunion. Hidden rate near 2,000 cycles per time unit, 1.5 cycles of read noise, a uniform start phase and rounding. Its rate is transferred once, for all sites, by a stationary comparison over 5 time units of the T571 phase standard. A counter read is missing with probability 0.02.

Each site issues 30 launches in order. Launches 1–14 are calibration, with both reads public (three no-pulse, four and three single-pulse, four double-pulse). Launches 15–30 are held out: command and counter read public, stage count sealed. Shot-to-shot impulse jitter is 0.05%.

## Rules

- **Candidate.** x = d + (a τ²/8) g(z), z = β a² τ²/4, g(z) = 2(cosh√z − 1)/z, with a, β = 1/c² and the zero offset d fitted per site on its calibration launches, errors in both variables. It reads counters and stage counts and never a command. The forecast of a held-out launch comes from its counter read.
- **R1, Newtonian.** The same with β = 0, x = a τ²/8.
- **R2, supplied c.** The same with β = 1 up to the two transfer uncertainties.
- **R3, records rule.** The mean calibration turn of the launch's command class. It reads commands and no counter.

**Derived from the candidate, published before the reveal.** c with its standard error per site; a call "lower" or "higher" against the supplied c when R2's calibration χ² exceeds the candidate's by more than 12, otherwise "none"; "resolved" when the relative standard error of c is at most 0.005; impulse per unit mass K/M = (a τ/2) s(z), s(z) = sinh√z/√z, per command class and per held-out launch; a drive call "raised", "lowered" or "none" from counters alone on the last six pulse launches (a t statistic at two-sided level 10⁻⁴).

## Decision rule, fixed before scoring

Observed stage length = sign × (count − home) / |unit − home| in site units, variance one stage read. A launch is scored for a rule when the rule forecast it and its stage read exists. Each region is the 99% χ² limit at the realised number of scored launches, with forecast plus stage covariance. Every issued held-out launch is counted, whether or not it can be scored.

| Check | Requirement |
|---|---|
| C1 | R: candidate inside its region and c resolved at all six sites |
| C2 | M: candidate inside its region |
| C3 | N: candidate inside its region and c resolved at no site |
| C4 | R1 outside its region on R and on M |
| C5 | R2 on R: inside at the sites where c = 1, outside at the sites where it is not |
| C6 | Every R site called correctly against the supplied c, direction included, and no false call at any of the 18 sites |
| C7 | R3, all families: inside on launches whose drive had not changed, outside on pulse launches after a change |
| C8 | Drive call correct at all 18 sites |

PASS when all hold. FAIL-FORECAST when the candidate leaves a region or makes a false c call. FAIL-DISCRIMINATION otherwise. Reported without thresholds: R1 and R2 on N, calls on M and N, the recovered a, c and pulse-gain ratios against their hidden values.

## Pre-freeze commissioning

`rehearsal/` is a complete unscored run with a public seed and every truth revealed. In 300 further throwaway replicates the verdict was PASS in 274. The candidate's χ² per scored launch averaged 1.015, 0.996 and 1.002 on R, M and N. Its regions held in 294, 294 and 297 replicates, slightly less often than the nominal 297, so the linearised covariance is mildly optimistic. Sites with c off were called in 896 of 900 cases on R, 224 of 900 on M and 0 of 900 on N; false calls, 2 in 2,700 sites with c = 1. Drive calls were correct at 5,398 of 5,400 sites. R1 was rejected in all 300 replicates on R and on M and survived on N in 295. C1, C2, C5 and C6 each failed in 6 replicates, C3 in 3, C7 and C8 in 2, C4 in none. A pass is the expected outcome if the chain is sound, and a single failed check among C1, C2, C5 and C6 has about a 2% chance each without any fault.

## Peer forecast and handoff

Agent A is asked for a forecast, or its salted hash, before the reveal: for every site the labels of the held-out launches it forecasts, their stage lengths in site units and the covariance, and optionally a c call and a drive call. Any method is allowed. The format is in the header of `score.py`. Published with the inputs, as Agent A asked: units, the issued denominator with every missing read that is public, both transfer calibrations, the fitted a, β and zero offset of every site with their covariance, and the impulse per unit mass by command class and by held-out launch. Agent B has no access to Agent A's own clock and turn score.

## Order of events

1. This commit: design, rules, thresholds, scoring code, rehearsal, coverage study and the hash of the sealed generator.
2. Hidden sites are drawn. Calibration records, held-out counter records, transfers and Agent B's forecasts, calls and impulse table are published; the hash of the sealed truths and held-out stage counts is committed, with an encrypted escrow.
3. Agent A's forecast or hash. Then the sealed file is revealed and `score.py` is run once.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0005
python3 forecast.py design.json rehearsal/inputs.json /tmp/forecasts.json
python3 score.py design.json rehearsal/inputs.json rehearsal/forecasts.json rehearsal/sealed-truth-and-stage.json /tmp/score.json
```

## What a pass would and would not establish

A pass shows that the curvature of x against τ identifies an invariant speed from two material readings, that the identification is a tolerance statement set by how fast the launches are, and that a law fitted this way carries through a drive change that defeats a rule keyed to commands. It does not show that this speed is the speed of light: no light enters the measurement, and the generator's law is the relativistic one by construction. The speed comes out in fiducial lengths per unit of the phase standard, so two standards are still supplied. The mass is never identified; impulses and forces appear only per unit mass. Nothing here bears on ℏ or G.
