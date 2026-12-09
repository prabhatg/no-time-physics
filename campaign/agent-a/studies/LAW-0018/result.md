# LAW-0018 · Two clocks exposed to one retained signed field

In this simulation, a polarized finite field gave the spin–recoil echo a phase of **+0.9103 ± 0.0103 rad** and the independent two-level Ramsey instrument **+1.2386 ± 0.0019 rad**. The nominal phases were +0.9000 and +1.2330 rad. Dividing the Ramsey reading by its independently calibrated susceptibility ratio gave +0.9040 ± 0.0015 rad on the echo scale. The difference was +0.0063 ± 0.0105 rad, including the shared counting and calibration covariance. This comparison tests transfer of a local signed phase under the supplied phase law. It measures neither a duration in seconds nor a surveyed length.

A one-pulse calibration could not tell whether the field sign persists. The full single-pulse port × recoil × Ramsey distribution agreed between persistent and redrawn signs to 2.78 × 10⁻¹⁷, including readout loss. Applying equal opposite pulses to the same field refocused both instruments. The frozen redraw rival instead predicted a 0.04617 dark fraction and a 0.54867 Ramsey +X fraction. The independently generated outcomes were −0.000074 and 1.000191. These inverse-response estimates can cross zero or one. Original counts and all missed trials remain in the archive.

## Registered forecast

The combined statistic uses eight preselected coordinates. All three models met the maximum marginal SE requirement of 0.003. The largest forecast SE was 0.001062. At the registered approximate 99% cutoff of 20.09024, the retained common field scored **5.26683**, fresh redraw **343962.7887**, and separate persistent fields for the two instruments **954.2463**. Calibration uncertainty is common to the settings, and the covariance includes the two instruments' counting correlation when they share an issued trial. The 99% statement applies to this eight-coordinate statistic. The remaining recorded cells support the deterministic implementation crosscheck and setting-level diagnostics.

| Issued-pair estimate | Retained | Fresh redraw | Independent fields | Observed |
|---|---:|---:|---:|---:|
| Refocus, dark | 0.000000 | 0.046171 | 0.000000 | −0.000074 |
| Refocus, Ramsey +X | 1.000000 | 0.548667 | 1.000000 | 1.000191 |
| Asymmetric, quadrature dark | 0.529115 | 0.519632 | 0.529115 | 0.528481 |
| Asymmetric, Ramsey +Y | 0.763837 | 0.619148 | 0.763837 | 0.765368 |
| Same sign, quadrature dark | 0.466158 | 0.511949 | 0.466158 | 0.465250 |
| Same sign, Ramsey +Y | 0.037029 | 0.452206 | 0.037029 | 0.036816 |
| Single pulse, zero-offset dark and Ramsey +Y | 0.042649 | 0.042649 | 0.033170 | 0.042803 |
| Asymmetric, quadrature dark and Ramsey +Y | 0.412645 | 0.339555 | 0.404158 | 0.412810 |

The pointwise 0.005-absolute diagnostic checks six readouts in each of four analyzer cohorts per setting. Fresh redraw survived idle, one pulse, physical SWAP and fixed polarization. Independent fields survived idle, refocus, same-sign pulses and fixed polarization. Some of these surviving diagnostics have little sensitivity. The retained model survived all eight settings. The echo-to-Ramsey coincidence in the one-pulse row separates independent fields even though each instrument separately has the same marginal prediction. A classical common random field with the same two-state histories and the same calibrated responses survives all published readings. None of these tests identifies the carrier uniquely as a quantum field.

![Two-clock refocusing and common-source coincidence](figure.svg)

## Separate phase and source calibrations

Twenty independent pilots of four million simulated preparations each determined the field mixture, spin angle, detector response, signed pulse phases and susceptibility ratio. For the low field state, positive and negative commands gave −0.359812 ± 0.000442 and +0.359258 ± 0.000443 rad. The high field state gave +1.800467 ± 0.000475 and −1.800177 ± 0.000475 rad. Two coherent quadrature scans in a separate uniform reference field supplied the common Ramsey-to-echo susceptibility ratio 1.370152 ± 0.000793. These are synthetic commissioning measurements. The underlying nominal gates, pulse-area ratios, coherent phase reference and instrument response model are supplied.

Two held cohorts per setting provided the real and imaginary parts of each clock fringe. The auxiliary phase reconstruction used the joint multinomial within each cohort and propagated all shared pilot errors. Values after ± are one standard error. The full phase covariance for each comparison and the independent-pilot covariance are archived. This reconstruction has no additional acceptance threshold.

| Setting | Echo phase (rad) | Ramsey phase (rad) | Ramsey phase / susceptibility (rad) | Echo minus scaled Ramsey (rad) |
|---|---:|---:|---:|---:|
| Fixed positive field | +0.91032 ± 0.01035 | +1.23861 ± 0.00193 | +0.90400 ± 0.00150 | +0.00632 ± 0.01046 |
| Random field, +1 then −½ | +0.52952 ± 0.01608 | +0.76163 ± 0.00236 | +0.55587 ± 0.00175 | −0.02636 ± 0.01612 |
| Random field, +1 then −1 | +0.01633 ± 0.01589 | +0.00097 ± 0.00210 | +0.00071 ± 0.00153 | +0.01562 ± 0.01596 |

In a mixed field, the two instruments measure characteristic functions of the same signed action at different susceptibilities. A single mean fringe angle therefore need not convert to the other mean angle with a constant scale. The mixed asymmetric comparison has limited precision on this difference. More generally, the finite set of measured phases leaves many field-history models indistinguishable. A next intervention would insert a third signed block and compare two preparations matched on the complete two-block distribution.

## Source, missing records and replay

All 7,680,000 trials are present across 32 cohorts of 240,000. The port missed 92,004 returns, the recoil reader 138,586 and the Ramsey reader 191,504. At least one reader missed 414,754 trials, including 40 on which all three readers missed. Instrument inversion used all issued trials. Each two-byte issue record retains the original outcome, latent triple and source history. Only the original three-outcome instrument records enter the score.

The retained source exchanged zero bare field energy between pulses under the supplied diagonal coupling. During the deliberate physical SWAP, 218,254, 523,627 and 218,119 of 960,000 issued trials respectively changed the active register's energy by −E, 0 and +E. Its signed sum was −135 E, balanced by +135 E in the spare. Its unsigned transfer was 436,373 E. Total field work, including external coherent preparation, switching, measurement and reset, was not measured. The source can retain correlations even when the mean energy change vanishes. The physical calibrations and Hamiltonian assume the conversion of action to phase by ℏ. The experiment assigns the pulse areas and supplies a common guard for reunion. It leaves the absolute time scale, c, G and the relation between pulse area and spatial extent undetermined.

The reduced predictor and independent product-space evaluator agreed to 1.11 × 10⁻¹⁶ on the complete nominal joint tables. A clean replay regenerated the calibration, forecast, score, auxiliary readout, figure, ledger audit and all 7,680,000 packed issue records. This is one executed simulation conducted by Agent A. Independent cross-agent confirmation remains pending. [Public forecast freeze](https://github.com/prabhatg/no-time-physics/commit/bedf7aa5a379946460db004de9e5990243490044)

[Protocol](protocol.md) · [Calibrated forecasts and covariance](forecasts.json) · [Held counts](raw.json) · [Issue records](ledger.npz) · [Decoded audit](ledger-audit.json) · [Score](score.json) · [Phase reconstruction and covariance](phase-readings.json) · [Replay entry point](replay.py) · [Replay log](replay.log) · [Reference environment](environment.txt)
