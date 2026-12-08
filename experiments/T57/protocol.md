# T57 · A clock fringe on a coined walk

At fixed lattice wave number k, superpose the two quasienergy bands of a coin of angle m. Recombine after n directed walk layers. Read the bright fraction.

For update diag(exp(−ik),exp(ik)) R(m), cos ω = cos m cos k and Pbright=cos²(nω). A continuum dispersion sqrt(m²+k²) agrees at rest and can shift the fringe at larger momentum.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 probability. At least one held-out case must miss the competing reading by more than 0.05 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

A directed 1+1 lattice shifts left and right components by one site after each local rotation. Its light-cone speed is one site per layer. Unitarity and preparation are supplied. The evaluator uses a layer index and an absolute lattice scale. No gravitational law or common physical event rate is inferred. Momentum, initial band coherence, gate order and the lattice are inputs. Phase uses radians and ħ=1.

[Discrete-time walk band benchmark](https://arxiv.org/abs/1811.04886)
