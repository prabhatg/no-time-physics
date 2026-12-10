# A biased detector can imitate a clock gain after a ring return

With 8,388,608 simulated preparations per arm, the finite reader detected the binding-induced phase shift on every trial. It also declared a shift on every trial with equal clocks and a 2% assignment-dependent detector bias. A subsequent zero-phase calibration reduced those false detections to 4 of 512 and preserved all 512 detections for the binding model. The correction assumes that the detector responds the same way during calibration and measurement.

![Detection counts before and after calibration](detections.svg)

| Model | 65,536 issues per arm | 8,388,608 issues per arm | Large budget with added calibration |
|---|---:|---:|---:|
| Binding-sensitive tag | 12 / 30 | 256 / 256 | 256 / 256 |
| Equal phases | 2 / 6 | 0 / 4 | 1 / 4 |
| Equal phases with biased reader | 6 / 16 | 256 / 256 | 1 / 3 |

Each cell gives detection counts for weaker / stronger binding, each out of 256 simulated trials. These are repeated draws from specified models. The calibration column uses the same signal counts as the middle column. The added reference samples were generated after the primary outcome, following a separately posted forecast. [Original registration](https://github.com/prabhatg/no-time-physics/issues/101) · [Secondary prediction](https://github.com/prabhatg/no-time-physics/issues/101#issuecomment-7585064686)

## A causal, finite readout

The earlier ring experiment used the crest of an ensemble probability curve, confirmed by a later observation. Here independent marker copies give 2,048 position issues at each sample. An antipodal count of at least 82 with fewer than 62 at home arms the instrument. The next home count of at least 123 schedules readout one sample later. The detector uses only that prefix. Across 512 moving trials the readout index ranged from 340 to 351 for weaker binding and 350 to 358 for stronger binding. None of 512 stationary controls fired. The rising edge precedes the old crests at 395 and 398. The instrument samples a different portion of the packet.

The simulated pair, spacing, Hamiltonian, preparation, discrete sampling and one-sample transmission delay are supplied. The program imports the public ring dynamics and position probabilities for the two positive-direction primary packets. Separate preparations supply the position record and the two-clock reading. The same trigger index selects a moving and stationary comparison. This is an ensemble simulation. No individual's first passage was measured. [Source model and records](../ring-return/README.md)

## Why more counts fail to identify the cause

In the opposite-tag subspace the interference quadrature is the imaginary part of the contact coherence multiplied by the conjugate uniform phase. Call this real value s. Logical plus occurs with probability (1+s)/2. Every issue randomly swaps which physical detector means plus. Unequal efficiencies on fixed physical ports average out because each port spends half its assignments on each label in expectation.

The mimic instead gives the detector assigned plus a factor 1.02 and the detector assigned minus a factor 0.98, only on the travelling arm. At zero true phase, the recorded plus fraction is then 1.02/(1.02+0.98) = 0.51. The independent port swap cannot remove a bias that follows the label. Both high-budget tests reliably detect a shift in recorded fractions. The primary one-sided pooled z decision alone cannot assign that shift to the clock. The two simulated effects need only cross the same threshold to produce the same decision. Their full distributions can differ.

## Extra calibration and its limits

For each arm inject an independent zero-phase reference through the same reader. With plus and minus efficiencies g and h, the recorded odds are the true odds multiplied by g/h. Divide by the zero-phase reference odds to remove this factor. Compare corrected log odds between the moving and stationary arms. The added counts are conditional on the observed detection totals. This experiment establishes a correction for stable efficiency ratios. It does not determine the extra launch budget, account for a change in the bias between runs, or derive a universal elapsed time. The Z3 check verifies the population odds identity under positive efficiencies. The finite-sample error rate comes from simulation.

## Replay

Use the two adjacent directories at the same revision. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and Z3 4.13.3. Run in this study directory in a fresh checkout.

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python -B experiment.py
python calibration.py
python audit.py
python check_smt.py
python figure.py
sha256sum -c SHA256SUMS
```

positions.npz stores home, antipode and other-site detections for 520 samples per record, including samples ignored after the trigger. Subtract their sum from 2,048 for losses. triggers.csv.gz records the arming and readout indices. ports.csv.gz retains both physical outputs, switch assignments, out-of-window events, rejected sectors and missed detections. decisions.csv.gz contains every primary score. injection.csv.gz holds the extra control counts and recalculated scores. audit.py independently reconstructs the first crossings, checks every issued denominator and recomputes the primary and secondary decisions. A null gate in summary.json denotes the smaller-budget biased control for which no threshold was forecast. Rendering, compression and floating-point bytes can depend on the environment.
