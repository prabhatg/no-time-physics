# G121 · Transport speed of a localized quantum packet

Launch a positive-band packet centered at k with Gaussian spectral rms width w. Read the change in its spatial centroid over 32 local steps.

Transport is the spectral average of cos(m) sin(k)/sin(ω), not generally the continuum speed. Compare two bandwidths. A continuum packet averages k/sqrt(m²+k²) over the same spectrum.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-07 sites/layer. At least one held-out case must miss the competing reading by more than 0.01 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

A directed 1+1 lattice shifts left and right components by one site after each local rotation. Its light-cone speed is one site per layer. Unitarity and preparation are supplied. The evaluator uses a layer index and an absolute lattice scale. No gravitational law or common physical event rate is inferred. Periodic lattice has 1024 sites, with the origin centered. Band preparation is calibrated. The lattice supplies distance.

[Discrete-time walk band benchmark](https://arxiv.org/abs/1811.04886)
