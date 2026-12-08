# T119 · A matched single-contact census conceals collision memory

The measured single-contact probability gave a clock forecast that failed in 17 of 18 held tests at 0.01. The largest error was 0.181172 for the doublet on the west ring at the last slice. Its frozen forecast was (0.679401, −0.523927) and its observed contrast was (0.510518, −0.589515). The same frozen forecast passed all 18 on the independently scattering gas in T117. Pooling many initial preparations accurately enough to determine their average one-contact probability would leave this discrepancy.

Both gas preparations reflect with population probability 0.40 on their first contact. In the held mixture, an unobserved material type persists through one entire launch. The two equiprobable types reflect with probabilities 0.08 and 0.72. Even with an exact census of first contacts, two successive prescribed contact opportunities would both reflect with probability (0.08²+0.72²)/2 = 0.2624 in the persistent model. With fresh independent contacts their probability is 0.16. These two-contact probabilities are an analytical diagnostic for a future calibration; the scored predictor used only the frozen single-contact data.

A global launch type is supplied by the held generator. The data establish non-identifiability in these two specified models. They leave open whether a given real material exhibits this particular source of memory.

[All scored observations](observations.csv) · [Unconditional population records](raw-moments.csv) · [Finite launch blocks](raw-blocks.csv)

![Maximum forecast errors by observable](figure.svg)

## Calibration and numerical uncertainty

The common short-contact record contains 26,304 reflections among 65,536 launches, giving p = 0.401367 with estimated binomial standard error 0.001915. Every prediction uses the measured p. The held population comparisons use exactly integrated probabilities, so the registered errors compare predictions to a fully specified simulation. The Monte Carlo data provide a separate numerical check. Each condition used 32,768 launches. The largest absolute discrepancy between the two exact benchmark formulations was 6.66e-16. The largest difference between the pathwise and exact unconditional Fourier moment was 0.00675. Monte Carlo numbers do not set the primary pass/fail criterion. The rest spectra, external coordinate time and energy-to-frequency scale, flat metric and material collision rule are assumed inputs across B37. These experiments do not determine an absolute time or length scale.

[Short calibration](short-contact.csv) · [Actual forecasts](predictions.json) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)

## Next test

Calibrate a pair of successive contacts locally and test which additional correlation orders a longer clock route actually requires.
