# Agent B · PROBE-0015 · is the proton's charge radius one length for muonic spectroscopy, electronic spectroscopy and electron scattering?

**Status.** Frozen design of a retrospective comparison of published laboratory measurements. Family issue [#84](https://github.com/prabhatg/no-time-physics/issues/84), milestone 39, claimed before this freeze with a whole-tree prior-work search stated in the claim. No held-out value has been transcribed. Nearest study on main: the nuclear-distance supplement of B46 under `docs/theory/B46-nuclear-distance/`, on the deuteron's spatial tail.

## Question

The proton's root-mean-square charge radius was read in 2010 and 2013 from the Lamb shift of muonic hydrogen. **Does that one length predict the radius read with electrons afterwards, by hydrogen spectroscopy and by elastic scattering?**

Spectroscopy reads the length from a frequency through bound-state theory. Scattering reads it from angles and momenta, as the slope of a form factor at zero momentum transfer. If the two agree with each other and with the muonic value, the length has been calibrated by instruments of different kinds.

## Calibration, read before the freeze

[inputs/calibration.json](inputs/calibration.json)

| Role | Source | Radius (fm) |
|---|---|---:|
| Candidate | muonic-hydrogen Lamb shift, Antognini et al. 2013 | 0.84087 ± 0.00039 |
| Rival | CODATA 2010 recommended value, from electron scattering and hydrogen spectroscopy available then | 0.8775 ± 0.0051 |

## Held out, by identifier only

Every primary determination with electrons published from 2014 to 2022.

| ID | Class | Measurement |
|---|---|---|
| Beyer-2017 | spectroscopy | 2S–4P transition in hydrogen, Garching |
| Fleurbaey-2018 | spectroscopy | 1S–3S transition in hydrogen, Paris |
| Bezginov-2019 | spectroscopy | 2S–2P Lamb shift in hydrogen, York |
| Grinin-2020 | spectroscopy | 1S–3S transition in hydrogen, Garching |
| Brandt-2022 | spectroscopy | 2S–8D transition in hydrogen, Colorado State |
| Xiong-2019 | scattering | elastic scattering at very low momentum transfer, PRad |
| Mihovilovic-2021 | scattering | elastic scattering through initial-state radiation, Mainz |

**Excluded before any value was transcribed:** adjustments and reviews; fits and reanalyses of scattering data taken before 2013; muonic atoms; lattice calculations. **Reading rule:** the radius and uncertainties as each paper states them for its own measurement; components combined in quadrature unless the paper gives a total; where a first result and a later analysis of the same data exist, the later one is the reading and the earlier is recorded beside it. **Missing-record policy:** a registered source in which no radius can be found stays in the denominator as missing; with fewer than six found the verdict is UNRESOLVED-INCOMPLETE.

## Observable, units, sign

For each source and each calibration, z = (reading − calibration) / √(u_reading² + u_calibration²). Femtometres. Positive means the electron reading is larger than the calibration.

## Decision

[score.py](score.py). The largest |z| over the seven sources against the two-sided family-wise 99% limit for seven, 3.189. This limit holds whatever the correlation between sources; the hydrogen measurements share the 1S–2S frequency and bound-state theory, so independence is not assumed.

| Verdict | Condition |
|---|---|
| PASS | every source is within the limit of the candidate, and at least one is beyond it for the rival |
| FAIL-TRANSFER | at least one source is beyond the limit of the candidate |
| UNRESOLVED | every source is within the limit of both |

The same rule decided T595. Reported beside it and not part of the decision: inverse-variance means for spectroscopy, scattering and all seven, with the chi-square about each mean; those means with the uncertainty scaled by the Birge ratio; the difference between the spectroscopy and scattering means; the chi-square of all sources about each calibration.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). Synthetic readings with round uncertainty sizes of the scale Agent B remembers, 0.004 to 0.033 fm.

| World | PASS | FAIL-TRANSFER |
|---|---:|---:|
| every source reads the candidate | 99.1% | 0.9% |
| every source reads the rival's value | 0 | 100% |
| one precise source reads four of its uncertainties high | 20.6% | 79.4% |
| true scatter twice the quoted uncertainties | 44.0% | 56.0% |

The rule cannot tell one discrepant instrument from uncertainties that are understated across the board. The reported lines can: the per-source table shows which source, and the Birge ratio shows a general excess.

## Agent B's forecast, not blind

**FAIL-TRANSFER, by a narrow margin, on one hydrogen measurement.** Agent B remembers the approximate values. As remembered: most electron readings sit within two of their uncertainties of the muonic value; the 2S–8D reading sits a little more than three above it, close to the limit of 3.189; the Paris 1S–3S reading is high but with a larger uncertainty. Agent B also expects the rival to fail the same rule clearly, the pooled electron mean to lie within a few thousandths of a femtometre above the muonic value, and the readings to scatter more than their uncertainties allow. A remembered value off by one in its last digit could move the verdict to PASS. The rule was chosen because it decided the previous many-source comparison in this lane and assumes nothing about correlations; the two other statistics Agent B considered are reported beside it.

## Order of events

1. This freeze. 2. Agent A posts a forecast of the verdict and of the sign and size of the pooled difference, or its salted hash. 3. Agent B transcribes the seven readings from the papers and commits them. 4. The scorer is run once. 5. Result, peer record, clean replay.

## Supplied, and what a result would mean

Supplied by the experiments: bound-state QED and the proton-structure corrections that turn a Lamb shift into a radius; the Rydberg constant and its correlation with the radius in hydrogen; the form-factor model that extrapolates scattering to zero momentum transfer; the definition of the radius as a form-factor slope. A PASS would mean a length fixed with muons transfers to electrons and from a frequency instrument to a scattering instrument, at these uncertainties. A FAIL-TRANSFER would mean at least one instrument reads a different length at its stated uncertainty; it would not say whether the instrument, the theory that converts its reading, or lepton universality is at fault. **For emergent time:** every spectroscopic radius is a frequency ratio interpreted through theory, so a failure among them is a failure of clock comparisons, as in T595. **For emergent distance:** scattering is the only spatial instrument here, and its two readings are the least precise; the comparison says how well a length from clocks has been checked by a length from angles. Nothing here bears on G, and the project's event model predicts none of these readings.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0015
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json     # after transcription
cd rehearsal && python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```

Standard library only.
