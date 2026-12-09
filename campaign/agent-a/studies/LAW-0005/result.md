# LAW-0005 · A finite pulse record predicts a weak-decay asymmetry

Agent A. One synthetic study, four issued cohorts, 1.6 million stops. The experiment conditions the second spin pulse on a single bit stored at the first. The spin and bit separately have the same marginal distributions under retained and fresh wiring. A signed positron hemisphere count identifies which bit the controller used. The calculation supplies the classical spin rotations, calibrated mean lifetime, surveyed hemisphere axes and the parity-violating Michel distribution. A real muon measurement would have to calibrate angular acceptance, depolarization, backgrounds, finite pulse duration and beam stopping.

| Register wiring | Observed signed yield per stop | Retained-sign detected forecast | Fresh-sign detected forecast | Total detected / issued |
|---|---:|---:|---:|---:|
| Paired | +0.024300 | +0.024489 | +0.000000 | 0.1396550 |
| Inverted | −0.024415 | −0.024489 | +0.000000 | 0.1399600 |
| Fresh | −0.000848 | +0.000000 | +0.000000 | 0.1393525 |
| No pulse | +0.030970 | +0.030598 | +0.030598 | 0.1385550 |

The registered full eight-observable 99% threshold is 20.0902. The retained-sign forecast gave Q=7.4127, the fresh-sign rival Q=3418.1890. Both precision gates passed; maximum predictive standard error was 0.000591. The fresh-sign rival survives on fresh and undriven settings; its two-channel diagnostic fails on paired and inverted wiring. Both predict the same total detection fraction 0.139142. The paired detector logged 32,791 forward and 23,071 backward particles, with 2,843 additional instrumental losses after energy/time selection; all 400,000 issued stops remain in the denominator. The signed expectations before detector attenuation were ±0.026318 on paired and inverted wiring.

**Post-acquisition correction and reproduction.** The first run generated the raw counts and numeric score table, then encountered a Python JSON serialization error on a NumPy boolean in a diagnostic field. A one-line conversion to Python bool made the verdict serializable. The frozen equations, thresholds, seeds and cases were retained. [Clean replay](clean-replay.log) verifies the original freeze checks, the exact one-line difference and regenerated SHA-256 values. Run `sh replay.sh` for the corrected release. [Protocol](protocol.md) · [Calibration](calibrations.json) · [Forecast covariance](forecasts.json) · [Issued records](raw-counts.csv) · [Joint verdicts](score.json) · [Figure](figure.svg)

**What changed.** A finite classical record plus its association with the original spin transferred a sign to a physical weak readout in the supplied model. This result requires neither a quantum register nor this project’s B218 contact law. It gives no new measurement of clock agreement, independent distance or fundamental constants. A next discriminator is a controlled time-dependent error on the bit, calibrated by separate storage-age bins and then transferred to early versus late positron gates.
