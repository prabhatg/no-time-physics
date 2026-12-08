# G181 · Momentum and heat of a finite recoil collector

The census-based prediction passed all 12 registered tests of signed impulse and deposited internal energy. At the first east snapshot, the exact mean deposited heat was 0.237281 mc². The forecast gave 0.237375. Replacing the incoming distribution by a particle with its mean momentum gave 0.000529. The finite trajectory estimate was 0.236419 ± 0.000772 mc² (one standard error across independent blocks).

A finite stationary receiver moving after capture expends part of the incoming energy on its center-of-momentum motion. Summing four-momenta per encounter predicts the remaining increase of rest energy of the compound. Opposite incoming impulses cancel in their mean while individual absorptions still produce internal energy. The single-mean rival passed all six impulse tests and failed all six heat tests. The calibration is shared with the clock readings in T117 and T118. The receiver mass and inelastic readout law were supplied separately.

[All scored observations](observations.csv) · [Unconditional population records](raw-moments.csv) · [Finite launch blocks](raw-blocks.csv)

![Maximum forecast errors by observable](figure.svg)

## Calibration and numerical uncertainty

The common short-contact record contains 26,304 reflections among 65,536 launches, giving p = 0.401367 with estimated binomial standard error 0.001915. Every prediction uses the measured p. The held population comparisons use exactly integrated probabilities, so the registered errors compare predictions to a fully specified simulation. The Monte Carlo data provide a separate numerical check. Each condition used 32,768 launches. The largest absolute discrepancy between the two exact benchmark formulations was 3.33e-16. The largest difference between the pathwise and exact collector reading was 0.00528. Monte Carlo numbers do not set the primary pass/fail criterion. The rest spectra, external coordinate time and energy-to-frequency scale, flat metric and material collision rule are assumed inputs across B37. These experiments do not determine an absolute time or length scale.

[Short calibration](short-contact.csv) · [Actual forecasts](predictions.json) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)

## Next test

Read impulse and heat after a sequence of finite captures that actually changes the receiver’s subsequent acceptance.
