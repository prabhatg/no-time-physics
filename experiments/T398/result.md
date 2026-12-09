# T398 · A flavor-only clock under reversal of two matter layers

The candidate missed 0/8 cases at the frozen 0.01 probability tolerance. Maximum absolute candidate error was 0.00012572018. The rival remains observationally indistinguishable on this tested instrument and grid. Its largest signed residual (forecast minus observed) was +0.00012572018 in case 7, forecast 0.39618811 and observed 0.39606239.

Issued 32,768 shots across 8 fixture settings; 31,288 returned, 880 missed return and 600 exhausted the record. Returned records include 0 vetoes. The largest absolute candidate-minus-independent difference was 6.6613e-16; changing numerical grid size changed the reference by at most 0. The spectral calculations without a grid use the same algebraic benchmark for both grid arguments.

The forecast composes real rotations of a Bloch vector. The independent benchmark diagonalizes a 2 × 2 complex flavor Hamiltonian for each slab and projects the final amplitudes. They share the prepared medium and physical law; each constant slab is solved without a stepping grid.

Two flavor amplitudes, vacuum mixing angle 0.36 rad, vacuum angular frequency, coherent unitary law, potential linear in signed medium density, a piecewise-constant one-dimensional medium, externally programmed slab exposures/order, ideal detection and ℏ=1. Coordinate exposure is a supplied time or length/c at c=1. No independent ruler, synchronization procedure or active gravity (G) enters. The flavor-sector toy prescribes forward scattering; it derives neither a weak vertex nor a physical neutrino beam.

The tested observation could falsify the rule with any absolute residual above 0.01. The outcome establishes instrument-level transfer conditional on the specified preparation and dynamics. A physical observation requires an apparatus realizing these operations. Next comparison: Use a transverse analyzer that retains the phase erased by ordinary flavor detection.

![Observed, candidate and rival readings on the eight settings](figure.svg)

[Signed scores and independent benchmark](scores.csv) · [Trial ledger](trial-ledger.csv) · [Frozen numerical forecasts](forecasts.json) · [Pre-score protocol](protocol.md)

Scoped pre-score commit: `3829653cc0acef1053142370e9ad5145dbd871b8`.

### Exact reciprocity supplement

Each slab propagator is symmetric in the chosen flavor basis. Transposing the product therefore reverses its order. Subtracting the normalization of row 1 from that of column 1 proves that the two off-diagonal transition moduli of any 2 × 2 unitary are equal. This gives equality of the ordinary flavor appearance probabilities under reversal for any number of slabs with this symmetry. Transverse quadratures and more than two flavors fall outside the conclusion. After the primary score, a Z3 check of the squared-modulus identity returned unsatisfiable for a counterexample. The transpose identity is the accompanying mathematical argument. [Solver query](reciprocity.smt2) · [Z3 version and result](proof-log.txt)
