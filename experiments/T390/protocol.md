# T390 · A signed current witness transfers to a second clock

## Question and frozen design

Does measuring the missing quadrature on an independent ensemble restore transfer to a Ramsey ancilla on new charged-particle contacts?

G452 exposed a missing imaginary bond quadrature. On a sacrificial subensemble measure site Z after a signed quarter-turn about X; this reads the initial Y. X and Z remain measurable on separate subensembles. The resulting tomography estimates enter a different apparatus, a controlled two-arm Ramsey clock. Gates use exp(−i a σ). The ideal quadrature analyzer unitary and its sign are supplied.

The candidate uses all three measured moments of the two-site state. The rival uses the real bond and site charge, setting the missing imaginary quadrature to zero. The shared calibration is in calibration.json. The source preparation parameters live in source.json for the benchmark only. The forecast uses the public instrument readings and operations in cases.json. The frozen numerical predictions for every issued case are in forecasts.json. Calibration, tolerance, controls and outputs were committed before running the evaluator.

## Readout, boundaries and controls

The analyzer reads a signed ancilla Y-port imbalance. The preparation apparatus supplies the three independent expectation values only. The signed residual is forecast minus benchmark, in polarization. The tolerance is 0.01 in this unit, an absolute discrimination threshold chosen to resolve percent-level effects. Any valid held-out row above tolerance falsifies transfer across this registered set. All preparations are deterministic ensemble configurations. Their Born probabilities model ideal ensemble measurements. They do not carry finite-shot sampling errors.

The path needs one transaction per contact plus one terminal return. A unit with fewer available transactions misses return. The recorder needs one free slot after return. Both failure channels retain an issued row and blank numerical measurement. The zero and active controls have full budgets. Missing readings are never assigned a physical zero.

Includes zero-contact or zero-tag response, a positive drive, or path-order or sign reversal, plus one budget test of each failure channel.

## Established benchmark, independent calculation and scope

The hidden evaluator propagates density matrices using complex matrix exponentials and Born effects. An eigensystem evaluation checks each contact. The forecast uses real rotations or quaternion multiplication, with the hop angle inferred from one population transfer. The simulator supplies a two-site geometry, ordered gates, each pulse area, absolute signs, a two-state Hamiltonian, transducer phases and the convention ℏ=1. Exposure is an integrated coupling, so converting a fitted phase to elapsed time requires independently known coupling. There is no macroscopic length, c or G in these equations. This is a synthetic model-class comparison. External clock synchronization, universal gravitational dynamics and laboratory verification are open. An experiment that would overturn the proposed rule is a held-out signed Ramsey error after the three measured Bloch moments and ordered drive are fixed.

Run `sh replay.sh` and inspect readings.csv, scores.json and figure.svg. The original signed residuals, including falsifications, are retained.
