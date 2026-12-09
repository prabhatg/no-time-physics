# G452 · A hidden quadrature defeats the real bond calibration

## Question and frozen design

Can one signed real bond witness and both local site occupations identify the stored current from a subsequent signed hop?

A single excitation is shared by two sites. Contact X swaps a charged excitation, Y is the same swap with a quarter-turn of the hopping phase, and Z is a differential on-site Stark tag. Gates are exp(−i a σ). A microstate has Bloch moments X,Y,Z. A population difference supplies Z, a real pair witness supplies X. The input phase branch is fixed by the source standard. B136 found preparations with identical site marginals. This protocol tests whether a measured real bond witness also suffices.

The candidate sets unmeasured Y to zero on every input. The rival assigns Y=X/2, consistent with the localized hopping calibration and with all observed preparation statistics. The shared calibration is in calibration.json. The source preparation parameters live in source.json for the benchmark only. The forecast uses the public instrument readings and operations in cases.json. The frozen numerical predictions for every issued case are in forecasts.json. Calibration, tolerance, controls and outputs were committed before running the evaluator.

## Readout, boundaries and controls

The predictor sees only X and Z and the issued contact. The source can prepare two density matrices with identical X and Z and opposite Y. A terminal site counter reads population and never sees the hidden preparation sign. Case strings are labels, excluded from both predictors. The signed residual is forecast minus benchmark, in occupation probability. The tolerance is 0.01 in this unit, an absolute discrimination threshold chosen to resolve percent-level effects. Any valid held-out row above tolerance falsifies transfer across this registered set. All preparations are deterministic ensemble configurations. Their Born probabilities model ideal ensemble measurements. They do not carry finite-shot sampling errors.

The path needs one transaction per contact plus one terminal return. A unit with fewer available transactions misses return. The recorder needs one free slot after return. Both failure channels retain an issued row and blank numerical measurement. The zero and active controls have full budgets. Missing readings are never assigned a physical zero.

Includes zero-contact or zero-tag response, a positive drive, or path-order or sign reversal, plus one budget test of each failure channel.

## Established benchmark, independent calculation and scope

The hidden evaluator propagates density matrices using complex matrix exponentials and Born effects. An eigensystem evaluation checks each contact. The forecast uses real rotations or quaternion multiplication, with the hop angle inferred from one population transfer. The simulator supplies a two-site geometry, ordered gates, each pulse area, absolute signs, a two-state Hamiltonian, transducer phases and the convention ℏ=1. Exposure is an integrated coupling, so converting a fitted phase to elapsed time requires independently known coupling. There is no macroscopic length, c or G in these equations. This is a synthetic model-class comparison. External clock synchronization, universal gravitational dynamics and laboratory verification are open. An experiment that would overturn the proposed rule is a calibrated current measurement revealing different terminal charge counts at the same X and Z.

Run `sh replay.sh` and inspect readings.csv, scores.json and figure.svg. The original signed residuals, including falsifications, are retained.

## Capacity-control correction

The original eight issued configurations included six science rows and two missing returns. The finite-recorder input accidentally inherited the insufficient return budget, which takes precedence over capacity. Both initial rows and both original commits remain in the scoped history. A ninth prospective control repeats the finite-recorder request with sufficient return budget and zero memory slots; it should report exhausted capacity, without a numerical reading. Science forecasts and the threshold are frozen as before.
