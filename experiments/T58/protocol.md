# T58 · Do two rest-calibrated clocks agree in motion?

Place a calibrated carrier and an ideal local phase reference at two lattice events separated by 40 layers and integer x. Prepare the band momentum for group speed x/40. Interrogate phases along integer event joins and resolve the branch with consecutive local phase increments.

Normalize (ω−kv) by rest m. Compare two materials at the same v and the Lorentz rate sqrt(1−v²). A universal Lorentz clock gives equal rest-normalized rates for both materials.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 rest-normalized phase rate. At least one held-out case must miss the competing reading by more than 0.01 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

A directed 1+1 lattice shifts left and right components by one site after each local rotation. Its light-cone speed is one site per layer. Unitarity and preparation are supplied. The evaluator uses a layer index and an absolute lattice scale. No gravitational law or common physical event rate is inferred. A phase reference and a uniform plane wave are supplied. Local intermediate phase increments resolve wrapping. The source clock is a carrier-to-reference measurement.

[Discrete-time walk band benchmark](https://arxiv.org/abs/1811.04886)
