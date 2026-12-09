# T396 · A signed chirality analyzer reads exchange order

The candidate missed 0/8 cases at the frozen 0.01 probability tolerance. Maximum absolute candidate error was 0.00012784454. The registered rival exceeds the threshold on 7/8 settings. Its largest signed residual (forecast minus observed) was +0.49783043 in case 5, forecast 0.81999867 and observed 0.32216824.

Issued 32,768 shots across 8 fixture settings; 31,288 returned, 880 missed return and 600 exhausted the record. Returned records include 0 vetoes. The largest absolute candidate-minus-independent difference was 6.6613e-16; changing numerical grid size changed the reference by at most 0. The spectral calculations without a grid use the same algebraic benchmark for both grid arguments.

The forecast acts on two SU(2)-singlet multiplicities. The reference diagonalizes 16-state tensor-product spin operators assembled from bit swaps. At every preparation it tests zero total spin and unit trace to 1e-10. The projectors and schedule are shared physical inputs; no numerical integration step is used.

Four j=1/2 legs meet at one vertex. SU(2) Gauss singlets, Hilbert tensor product, pair Hamiltonian proportional to its singlet projector, reciprocal exchange, exponential unitary gates, projective Born measurement, and ℏ=1 are supplied. The programmed signed pulse exposure is an external temporal unit and the order is externally controlled. Neither spatial length, light speed nor G enters. This tests a non-Abelian finite-vertex kinematic sector; it supplies neither continuum SU(3) QCD nor spatial gauge propagation.

The tested observation could falsify the rule with any absolute residual above 0.01. The outcome establishes instrument-level transfer conditional on the specified preparation and dynamics. A physical observation requires an apparatus realizing these operations. Next comparison: Insert an unread meter and look for backaction on a nominal inverse pair.

![Observed, candidate and rival readings on the eight settings](figure.svg)

[Signed scores and independent benchmark](scores.csv) · [Trial ledger](trial-ledger.csv) · [Frozen numerical forecasts](forecasts.json) · [Pre-score protocol](protocol.md)

Scoped pre-score commit: `d082d3af81733aef80924b7665436c59c1892ebe`.
