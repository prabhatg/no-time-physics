# T118 · First-return selection by a point station

All 48 phase forecasts passed at 0.01 across 16 eligible first-return events on two rings. The largest complex error was 0.002432 for the ladder on the west ring at gate 395/33, on ray 1. That gate captured 0.0393984 of original launches. Its forecast ladder contrast was (0.754857, −0.011078), and its held reading was (0.754682, −0.013504). The model using laboratory phases missed all 48 readings. The largest absolute error in an unconditional event probability, including timeout, was 0.001367.

The west station missed 0.235050 of original launches by its deadline of 24. The east station missed 0.150800. These are timeouts at the ideal first-crossing detector. Their complements, 0.764950 and 0.849200, are cumulative return probabilities. The prediction preserves zero-probability gate opportunities as well as resolved, positive captures. Its exact numerical gate times require the prescribed geometry and inertial laboratory frame. The station is a separate apparatus from the finite detector in B35.

[All scored observations](observations.csv) · [Unconditional population records](raw-moments.csv) · [Finite launch blocks](raw-blocks.csv)

![Maximum forecast errors by observable](figure.svg)

## Calibration and numerical uncertainty

The common short-contact record contains 26,304 reflections among 65,536 launches, giving p = 0.401367 with estimated binomial standard error 0.001915. Every prediction uses the measured p. The held population comparisons use exactly integrated probabilities, so the registered errors compare predictions to a fully specified simulation. The Monte Carlo data provide a separate numerical check. Each condition used 32,768 launches. The largest absolute discrepancy between the two exact benchmark formulations was 1.57e-16. The largest difference between the pathwise and exact unconditional Fourier moment was 0.00438. Monte Carlo numbers do not set the primary pass/fail criterion. The rest spectra, external coordinate time and energy-to-frequency scale, flat metric and material collision rule are assumed inputs across B37. These experiments do not determine an absolute time or length scale.

[Short calibration](short-contact.csv) · [Actual forecasts](predictions.json) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)

## Next test

Let a finite response window select these returning material clocks and repeat the gate-resolved comparison.
