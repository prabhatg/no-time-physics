# G453 · A joint clock-port and material record tests factorization

## Question and frozen design

Can the same contact calibration give a material/clock coincidence frequency beyond the two individual mean readings?

The measured clock is an interferometer with one bypass arm and one arm that drives a finite two-state material marker. Both begin uncorrelated. The material is retained through the ordered contacts and the clock arms reunite. This defines an effective quantum event rule with explicit detector memory. B145 partial measurements calibrated outcome probabilities but left conditional phase backaction open.

The candidate uses the joint two-outcome Born effect from the entangled clock and marker. The rival uses the correct individual final marginals and multiplies their probabilities. The shared calibration is in calibration.json. The source preparation parameters live in source.json for the benchmark only. The forecast uses the public instrument readings and operations in cases.json. The frozen numerical predictions for every issued case are in forecasts.json. Calibration, tolerance, controls and outputs were committed before running the evaluator.

## Readout, boundaries and controls

The issued coincidences are unconditional frequencies of clock X+ and the stated positive marker port, referenced to all ideal ensemble preparations. No success-only postselection is used. The signed residual is forecast minus benchmark, in joint probability. The tolerance is 0.01 in this unit, an absolute discrimination threshold chosen to resolve percent-level effects. Any valid held-out row above tolerance falsifies transfer across this registered set. All preparations are deterministic ensemble configurations. Their Born probabilities model ideal ensemble measurements. They do not carry finite-shot sampling errors.

The path needs one transaction per contact plus one terminal return. A unit with fewer available transactions misses return. The recorder needs one free slot after return. Both failure channels retain an issued row and blank numerical measurement. The zero and active controls have full budgets. Missing readings are never assigned a physical zero.

Includes zero-contact or zero-tag response, a positive drive, or path-order or sign reversal, plus one budget test of each failure channel.

## Established benchmark, independent calculation and scope

The hidden evaluator constructs the full path × marker density operator, exponentiates a controlled Hamiltonian at every contact and applies a terminal Born effect. An eigensystem check recomputes the four-state propagator. The forecast reduces the retained detector to a unit quaternion and Bloch vector and computes the required moment. The path and marker Hilbert spaces, coherent initial arm splitter, contact order and areas, gate axes, ℏ=1, recombination phase and marker energy gap are supplied. The branch-level geometry has no metric distance. c and G do not enter. This is a synthetic model-class comparison. External clock synchronization, universal gravitational dynamics and laboratory verification are open. An experiment that would overturn the proposed rule is a clock/material coincidence frequency that differs from the two-body prediction while both marginal readings agree.

Run `sh replay.sh` and inspect readings.csv, scores.json and figure.svg. The original signed residuals, including falsifications, are retained.
