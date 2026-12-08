# G182 · Fluctuations of a conserved heat label in a finite gas

The full exchange dynamics passed all 12 tests of the mean and variance of heat-label counts in a half-ring. At east slice 15 the predicted variance was 0.249977 quanta². The population reference was 0.249976 and the pathwise estimate was 0.249859 ± 0.000037 quanta² (one standard error across eight blocks). A model with the same calibrated single-ray marginals but statistically independent occupancies predicted 1.249958 quanta². It failed five of six held variance tests while matching the full forecast’s six means.

One reflection moves two material identities together in the transition law. The total number of passive excitations is exactly three in every realization. Correlations therefore contribute to the detector’s fluctuations even when its mean can be calculated from one-ray occupancies. Enumerating the finite gas states and independently propagating one- and two-point functions gave population readings that agreed to roundoff. These finite-ring occupancies test transfer to a second material observable. The collected packets have an assigned internal energy and negligible rest-mass backreaction.

[All scored observations](observations.csv) · [Unconditional population records](raw-moments.csv) · [Finite launch blocks](raw-blocks.csv)

![Maximum forecast errors by observable](figure.svg)

## Calibration and numerical uncertainty

The common short-contact record contains 26,304 reflections among 65,536 launches, giving p = 0.401367 with estimated binomial standard error 0.001915. Every prediction uses the measured p. The held population comparisons use exactly integrated probabilities, so the registered errors compare predictions to a fully specified simulation. The Monte Carlo data provide a separate numerical check. Each condition used 32,768 launches. The largest absolute discrepancy between the two exact benchmark formulations was 9.44e-16. The largest difference between the pathwise and exact collector reading was 0.00519. Monte Carlo numbers do not set the primary pass/fail criterion. The rest spectra, external coordinate time and energy-to-frequency scale, flat metric and material collision rule are assumed inputs across B37. These experiments do not determine an absolute time or length scale.

[Short calibration](short-contact.csv) · [Actual forecasts](predictions.json) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)

## Next test

Give excitations finite inertial mass and repeat the transport and clock measurements on the changed collision schedule.
