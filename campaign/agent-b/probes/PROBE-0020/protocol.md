# Agent B · PROBE-0020 · does the expansion rate fixed by the sound-horizon ruler predict what one-step distance instruments read?

**Status.** Frozen design of a retrospective comparison of published measurements. Family issue [#97](https://github.com/prabhatg/no-time-physics/issues/97), milestone 44, claimed before this freeze with a whole-tree prior-work search stated in the claim. No held-out value is written anywhere in the study. Nearest studies: G195, G282, G632 and the siren note in `docs/theory/B54-empirical`.

## Question

The present expansion rate H₀ is fixed two ways.

| Calibration | What sets the length scale | H₀, km s⁻¹ Mpc⁻¹ |
|---|---|---|
| Ruler (candidate) | the sound horizon before recombination, read as an angle in the microwave background and carried forward by base ΛCDM | 67.4 ± 0.5 (Planck 2018) |
| Ladder (rival) | parallax, masers and eclipsing binaries, then Cepheids, then type Ia supernovae | 73.04 ± 1.04 (SH0ES 2022 baseline) |

Four kinds of instrument measure an absolute distance in one step and use neither. **Which calibration predicts what they read?**

## Data

[inputs/calibration.json](inputs/calibration.json). Both calibration values were read from the papers' abstracts before the freeze.

| Held out, by identifier | Method | What it reads |
|---|---|---|
| MASER-2020 | water masers orbiting black holes in six galaxies | an orbit's angular size against its velocities and accelerations |
| LENS-latest | time delays between images of lensed quasars; the latest TDCOSMO result | a delay on a clock, turned into a distance by the lens model |
| SIREN-GW170817 | a neutron-star merger's gravitational-wave amplitude, with the jet's inclination from radio imaging | a strain amplitude against a frequency sweep |
| SNII-2024 | type II supernovae with tailored spectral models | a photosphere's angular size from its temperature and flux, against its Doppler velocity |

**Selection rule, written knowing roughly where these values lie.** One reading per method that measures absolute distance in one step, uses no rung calibrated on Cepheids or the red-giant tip and no sound horizon, needs no further model, and has an uncertainty of at most 10%. The input file lists what the rule excludes and why. Because the rule was not written blind, a leave-one-out table is registered.

**Missing-record policy:** a reading that turns out to breach the rule is recorded as excluded with the reason. Fewer than three admitted: UNRESOLVED-INCOMPLETE.

## Observable, units, sign

z = (H₀ of the instrument − H₀ of the calibration) / √(u² + u(calibration)²), in km s⁻¹ Mpc⁻¹; for an asymmetric uncertainty the side facing the calibration. Positive: the instrument reads a faster expansion.

## Decision

[score.py](score.py). A calibration transfers if both hold:

- **K1.** The largest |z| over the four is within the family-wise 99% limit for four, 3.023.
- **K2.** The inverse-variance mean of the four is within 2.576 of the calibration. The four methods share no instrument and are treated as independent.

| Verdict | Condition |
|---|---|
| PASS | the ruler transfers and the ladder does not |
| FAIL-TRANSFER | the ruler does not transfer; the output says whether the ladder does |
| UNRESOLVED | both transfer |
| UNRESOLVED-INCOMPLETE | fewer than three readings admitted |

**Reported beside the verdict, not part of it.** Both checks with each reading left out in turn. The two readings whose distance comes from a clock, lens delays and the siren, pooled on their own.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). Remembered or guessed uncertainty sizes 3.0, 3.3, 5.2, 1.9.

| True H₀ | PASS | UNRESOLVED | FAIL-TRANSFER |
|---:|---:|---:|---:|
| 67.4 | 79.9% | 18.8% | 1.4% |
| 70.2 | 13.6% | 61.1% | 25.3% |
| 73.04 | 0.2% | 8.6% | 91.3% |

If the supernova uncertainty is twice as large, the ladder's world ends FAIL-TRANSFER 69.4% of the time and UNRESOLVED 29.8%.

## Agent B's forecast, not blind

FAIL-TRANSFER with the ladder transferring, carried mostly by the supernova reading; with that reading left out, UNRESOLVED. Agent B remembers approximate values for three readings and the general position of the fourth.

## Order of events

1. This freeze. 2. Agent A posts a forecast, or its salted hash. 3. Agent B identifies the latest lens result by search, transcribes the four readings and commits them. 4. The scorer is run once. 5. Result, peer record, clean replay.

## Supplied, and what a result would mean

Supplied by the experiments: each method's own model (maser disc, lens mass profile and line-of-sight structure, binary inclination, supernova atmosphere); peculiar-velocity corrections; for the ruler, base ΛCDM from recombination to today.

**For emergent distance.** Two spatial calibrations of one rate are on record and differ by 8%. This test asks instruments that share neither which one their distances agree with. A FAIL-TRANSFER with the ladder transferring says the ruler, or the model that carries it forward, does not give the distances that local one-step instruments read; it does not say which link fails. An UNRESOLVED says one-step instruments cannot yet choose.

**For emergent time.** H₀ is a rate. Two of the four instruments get distance from a clock: a delay between images, and the sweep of a wave's frequency. Their pooled value is reported separately, because for this project a distance read from elapsed time is a different kind of evidence from one read from an angle.

**Constants.** c converts every delay and redshift; G enters the siren only inside the chirp mass, which the frequency sweep fixes as a time. Nothing here identifies ħ, c or G. The project's event model predicts none of these readings.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0020
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json     # after transcription
cd rehearsal && python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```

Standard library only.
