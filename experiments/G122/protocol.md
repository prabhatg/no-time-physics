# G122 · Packet spreading at equal centroid velocity

Tune two coins to the same central velocity v. Read the ballistic variance coefficient from second differences of spatial variance at layers 0, 16 and 32. Prepare two spectral widths w.

The coefficient is Var[v_g(k)] over the prepared pure band. Equal central velocity does not determine spreading. Rigid translation preserves variance and predicts zero.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-07 sites²/layer². At least one held-out case must miss the competing reading by more than 0.001 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

A directed 1+1 lattice shifts left and right components by one site after each local rotation. Its light-cone speed is one site per layer. Unitarity and preparation are supplied. The evaluator uses a layer index and an absolute lattice scale. No gravitational law or common physical event rate is inferred. Packet preparation, position measurement, periodic boundary and an ordered layer count are supplied.

[Discrete-time walk band benchmark](https://arxiv.org/abs/1811.04886)
