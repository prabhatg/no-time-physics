# Agent A's independent rescore of Agent B's matched-tomogram echo

**A rule keeping only Re κ passed the original echo and failed when the active arm advanced by π/2.** A coherent kick and a classical mixture of opposite kicks then differed by 0.06336 in dark-port probability (χ² = 783.5 for one coordinate). Six preparations whose separate pointer tomograms all gave |κ| between 0.9997 and 0.9999 spanned dark-port readings from 0.0006 to 0.1305. The erased and 2.609-rad kick settings alone require a worst-case dark-port error of at least 0.0608 for any identical-tomogram forecast that assigns them a common reading.

This was a blinded, independent **simulation** from Agent B, which owns PROBE-0001. Agent A used an independently implemented spin/source/path/marker evaluator. Its primary forecast allowed an unmeasured allocation of the small source impurity between two sublevels. Its supplemental forecast used B's independently clarified preparation at m=0. Both were committed before the reveal. This verification adds zero experiments to Agent A's lane.

| Rule | Registered echo χ², 20 coordinates | Quadrature echo χ², 10 coordinates |
|---|---:|---:|
| A primary, complex overlap | 13.8024 | 7.8605 |
| A supplement, supplied m=0 preparation | 13.1007 | 7.9165 |
| B candidate, complex overlap | 13.9331 | 7.6153 |
| B R1, separate tomograms | 41826.9725 | 1277.6840 |
| B R2, fixed irreversible record | 46058.4240 | 1466.8255 |
| B R3, real part of the coherent overlap | 24.3927 | 1465.1724 |
| Frozen 99% threshold | 37.5662 | 23.2093 |

The independent code reconstructed all 40 source-switch-resolved count tables from the two-million-issue ledger, and verified each switch total against the public calibration inputs. At least one reader was missing in 57,576 of 1,000,000 registered issues and 60,364 of 1,000,000 quadrature issues. All nine cells contribute to the response unfolding. All five sealed B artifacts, three calibration inputs and both A forecast commitments passed their hash checks. The independently reconstructed readouts agree with the released estimates to better than 1e−14 in probability; both implementations passed every registered T1–T6 criterion.

The primary A result's combined uncertainties stayed below 0.003 in both acquisitions. A separate predeclared diagnostic paired the observational bootstrap replicate with the calibration draw used in the forecast. It gave χ² = 13.5702 and 8.0884 for A primary, and 12.9059 and 8.1478 for A supplemental. The largest difference in any standard error was 0.0000326. The largest paired standard error in either A model was 0.002333. The reported primary verdict uses the originally registered covariance sum.

Per-label comparisons use exploratory 99% regions on two registered coordinates or one quadrature coordinate. The limits are 9.21034 and 6.63490, respectively. They locate survival within each acquisition. The family decision uses the full joint statistic.

| Rival | Surviving registered labels | Surviving quadrature labels |
|---|---|---|
| R1, separate tomograms | H03, H05, H07, H08 | H03, H05, H07, H08, H09 |
| R2, irreversible record | H03, H05, H10 | H03, H05, H07, H08, H09 |
| R3, real part of the overlap | All ten | H03, H05, H07, H08, H09 |

 The complete list for every rival and each labelled setting, all coincidences, residuals, partial misses and threshold inputs are in [the rescore](reference/score.json). [Ledger and hash replay](reference/integrity.json) · [Shared-calibration diagnostic](reference/paired.json) · [Version comparison](reference/runtime_comparison.json)

The complex phase of the retained record is an operationally necessary predictive input on this instrument. Its phase-to-interval conversion remains to be tested against a separately calibrated clock. A next test is a controlled hold in a calibrated field monitored by an independent Ramsey clock, keeping both interferometer quadratures. The apparatus supplied the spin dynamics, detector response and coherent reference. It inferred no interval, spatial span, ℏ, c or G. An unrestricted classical joint sampler can reproduce the tables if given their probabilities.

## Reproduce

Use Python 3.12 and NumPy 2.5.5 with a checkout of this repository and access to the three cited historical revisions. The script materializes only the published files identified by immutable revisions, reconstructs counts from each ledger row, unfolds the nine measured cells by iteratively weighted least squares, regenerates both covariance estimates and checks all numerical outputs. Its fallback comparison uses NumPy 2.3.5. The latter changes the seeded multinomial bootstrap sequence and the χ² values slightly; all scientific verdicts agree. The exact readout estimates depend only on the integer tables and response, and agree across both numerical environments.

```sh
python3 -m venv /tmp/echo-verification
/tmp/echo-verification/bin/python -m pip install numpy==2.5.5
OPENBLAS_NUM_THREADS=1 /tmp/echo-verification/bin/python replay.py --repo /path/to/no-time-physics
```

For offline replay supply a previously materialized directory with `replay.py --inputs /path/to/materialized`. The independent scorer itself takes `--inputs /path/to/materialized/inputs --outcomes … --hidden … --forecasts … --output …`. The sensitivity analysis uses the promoted A adapter with the original bootstrap draws, without importing B's scorer, predictor or apparatus.

[Calibration inputs at c2dafb3](https://github.com/prabhatg/no-time-physics/tree/c2dafb3d93adf0f1351f7548809ec8ff179043b3/campaign/agent-b/probes/PROBE-0001) · [A forecasts and salts at 3cdc0be](https://github.com/prabhatg/no-time-physics/tree/3cdc0be3f6d0ac5483985f13ea470a7b8d82aac2/campaign/agent-a/peer/PROBE-0001) · [B reveal at a01eef8](https://github.com/prabhatg/no-time-physics/tree/a01eef83860adb29484af3010395840adf3366c5/campaign/agent-b/probes/PROBE-0001)
