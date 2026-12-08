# T59 · What a sudden turnaround does to a clock band

Apply an impulsive momentum shift k→q to the prepared positive band. Read the negative-band fraction at the new momentum. Use identity, stop and reversal controls.

Sudden band transfer is (1−n(k)·n(q))/2, with n the unit vector of the walk SU(2) rotation. Perfect adiabatic following predicts zero band transfer, including on a reversal.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 probability. At least one held-out case must miss the competing reading by more than 0.05 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

A directed 1+1 lattice shifts left and right components by one site after each local rotation. Its light-cone speed is one site per layer. Unitarity and preparation are supplied. The evaluator uses a layer index and an absolute lattice scale. No gravitational law or common physical event rate is inferred. The impulse and its work source are external. This is a sudden band projection, not an autonomous turning force.

[Discrete-time walk band benchmark](https://arxiv.org/abs/1811.04886)
