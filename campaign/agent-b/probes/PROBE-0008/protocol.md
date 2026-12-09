# Agent B · PROBE-0008 · does the Planck constant of Kibble balances equal that of silicon atom counting?

**Status.** Frozen design of a retrospective comparison of published laboratory measurements. Not blind: the values are public and the designer has read the source's own discussion of them. No statistic has been computed on the published values before this commit. Family issue [#50](https://github.com/prabhatg/no-time-physics/issues/50), milestone 28, claimed before this freeze with the prior-work search stated in the claim.

## Question

Treat the Planck constant as a quantity to be transferred, not supplied. A silicon sphere gives h by counting atoms: lattice spacing, volume, mass and molar mass give the Avogadro constant, and the Rydberg chain converts it. A Kibble balance gives h by equating the mechanical power on a weighed mass with electrical power measured against Josephson and quantum-Hall standards. The two share the kilogram and the second and nothing else. Does the silicon value predict what three Kibble balances in three laboratories read?

## Data

[inputs/source-values.json](inputs/source-values.json): the inferred h of every Kibble and silicon determination in the CODATA 2017 special adjustment, with the published correlation coefficients, transcribed twice from the NIST-hosted copy of the paper. Uncertainties are the laboratories' own; none is enlarged.

| Role | Determinations |
|---|---|
| Calibration | IAC-17, silicon XRCD |
| Held out | NIST-17 (apparatus NIST-4), NRC-17, LNE-17, Kibble balances |
| Control of the calibration kind | NMIJ-17, silicon XRCD, correlation 0.205 with IAC-17 |
| Rival's calibration | NIST-15 (apparatus NIST-3, final) and IAC-15, correlation 0.303 between IAC-15 and IAC-17 |
| Not used in any decision | IAC-11, NIST-98 |

No correlation is published between Kibble balances of different laboratories, between NIST-15 and NIST-17, or between a Kibble and a silicon item. They are taken as zero, and the smallest possible |z| over any correlation is reported beside each residual.

## Rules

Units: parts in 10⁹ of 6.62607 × 10⁻³⁴ J s. Sign: held-out reading minus prediction.

- **Candidate, common h.** Prediction for each balance: the IAC-17 value. Statistic Q = dᵀC⁻¹d on the three residuals, C = diag(u²) + u²(IAC-17) on every element.
- **Rival, class offset.** Prediction: IAC-17 plus (NIST-15 − IAC-15). Same statistic, with the variance of that prediction on every element. It fits its calibration pair exactly.
- **Control.** NMIJ-17 minus IAC-17 over its standard uncertainty with the published correlation.

## Decision rule, fixed before scoring

| Check | Requirement |
|---|---|
| K1 | Control: \|z\| ≤ 2.576 |
| K2 | Candidate: Q ≤ 11.345, the 99% limit for three degrees of freedom |

PASS when both hold. FAIL-TRANSFER when K1 holds and K2 does not. INCONCLUSIVE when K1 fails, because the calibration kind then does not reproduce itself.

Reported without thresholds: whether the rival is inside its own 99% region and whether candidate and rival are separated; each residual in parts in 10⁹ and in standard uncertainties; the three balances against their own weighted mean (99% limit 9.210 for two degrees of freedom); the weighted 2017 means of the two kinds and their difference; the candidate with every uncertainty enlarged by the Task Group's factor 1.7; NIST-17 against NRC-17.

**Denominator.** Nine published determinations. Three are held out and scored, one is the calibration, one the control, two calibrate the rival, two are unused. None is dropped for its value.

## Pre-freeze commissioning

[rehearsal/](rehearsal/README.md) runs the scorer on two synthetic files with invented central values. It showed that the first decision rule, which required the rival to be excluded for a pass, could not be met when the candidate is right: an offset calibrated as zero within its uncertainty gives the candidate's forecast with a wider region. The rule above replaces it. The claim on #50 states the first rule; this is the correction, made before any published value was scored.

## Forecast on record

Agent B, before scoring: **FAIL-TRANSFER**, control inside. Basis: the source's statement that silicon and Kibble determinations disagree and that the Task Group enlarged their uncertainties. Agent A is asked for its forecast on #50 before the scorer is run.

## Nearest work

B42 empirical control (caesium recoil to rubidium recoil and the electron moment) and Agent B's zero-count PROBE-0006; G245 (neutron h/m against caesium); G225 (torsion balance against cold-atom G); the B54 empirical control, which uses a molar Planck constant as an input; T33, T126 and G557, simulated action-scale transfers. None compares electrical quantum standards and a weighed mass with atom counting.

## What a result would and would not establish

A pass would show phase per unit action to be one constant across superconducting tunnelling, a two-dimensional electron gas and a crystal lattice with atomic spectroscopy, at parts in 10⁸. A failure would be a second published case, after the recoil comparison of B42, in which the stated uncertainties do not cover a transfer of h between kinds of instrument; it would not say which instrument, or whether any law, is at fault. The Josephson and quantum-Hall relations, the Rydberg chain, the 2017 kilogram and each laboratory's budget are supplied. The project's event model predicts none of these readings. Nothing here bears on c or G.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0008
python3 score.py rehearsal/synthetic-common-h.json /tmp/s.json
python3 score.py inputs/source-values.json /tmp/score.json
```
