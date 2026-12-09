# G615 · Two independent clock readers retain a shared-stop coincidence

Does independence of two readout devices imply independence of their output bits on a stochastic stop?

## Decision inherited from earlier evidence

The finite-source opening retained an informative same-issue covariance and recoil. This test asks what a finite, unrefreshed heat source leaves in an independently instrumented clock gate.

## Candidate and rival

Average the product of the two conditionally independent responses over the common kth-emission time. Products of transforms at mu−i omega determine the coincidence. The rival draws independent stop times from the identical marginal law and predicts zero covariance, despite fitting both clock means.

## Calibration and transfer

Single-emitter calibration fixes each lifetime rate in inverse bench time. Independent Ramsey rotations fix omega (rad/bench time), two-step activation fixes mu. Calorimeter single-pulse energy and gate deadline use independent bench units. Exact generator settings are transferred with no finite calibration noise.

## Operator and evaluator

The optical receiver tags emitted energy/color and opens its gate at kth arrival. The phase clock gives one Ramsey bit, and an independent two-step irreversible clock closes a latch after two chemical activations. Their outcomes share the stopping gate. Sufficient raw counts retain their joint contingency table when they are read.

The apparatus supplies independent exponential emitter lifetimes in a common time unit, equal-start preparation, the irreversible emission approximation, oscillator radians per time and chemical activation rates. The clocks do not act back on the source. These comparisons cannot establish an absolute time scale or a quantum origin of the lifetime law.

## Controls, holdouts and rejection

There are 80,000 independent issues per row, deterministic PCG64 seed. The nominal probability window 0.012 exceeds six worst-case Bernoulli standard errors. Heat rows use a wider 0.04 energy-unit bound fixed against their support. Raw source-dark and late counts are included in the yield study. Other cascades are allowed to run to completion.

Every row and registered absolute tolerance is in inputs.json. The numerical forecasts (including controls) are in forecasts.json. A candidate or rival fails a channel if its absolute deviation exceeds that channel’s tolerance. All held-out channels must meet the bound for an overall pass. The native scales and thresholds are fixed before acquisition. Separate rows from a common preparation are dependent.

## Computation

The forecast sums the hazards of the remaining sources and recurses over removal order. The simulator independently samples one lifetime per emitter and sorts the resulting timestamps. A chemical clock uses two separately drawn lifetimes; Ramsey output is a sampled binary projection. Seed and finite sampling account for numerical forecast residuals.


