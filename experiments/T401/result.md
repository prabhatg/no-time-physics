# T401 · A coherent recoil parity selection restores a fringe

The candidate missed 0/8 cases at the frozen 0.01 probability tolerance. Maximum absolute candidate error was 0.00022339027. The registered rival exceeds the threshold on 6/8 settings. Its largest signed residual (forecast minus observed) was +0.4433705 in case 4, forecast 0.55266569 and observed 0.1092952.

Issued 32,768 shots across 8 fixture settings; 31,288 returned, 880 missed return and 600 exhausted the record. Returned records include 10,778 vetoes. The largest absolute candidate-minus-independent difference was 2.2204e-16; changing numerical grid size changed the reference by at most 2.2204e-16. The spectral calculations without a grid use the same algebraic benchmark for both grid arguments.

The forecast uses the analytic two-body momentum, Gaussian overlap exp(−Δp²/(8σ²)) and Gaussian tails. The benchmark solves conservation of total energy by bisection, constructs both momentum-space wavefunctions, and integrates masked intensities at 1,024 and 4,096 intervals to ten widths beyond the peaks. These solvers share a prepared state and measurement model.

One-dimensional outgoing positive-momentum bin, parent rest preparation, on-shell two-body relativistic energies for the line centers (c=1), Gaussian recoil wavefunctions of calibrated RMS width, prescribed mass eigenvalues, labeled orthogonal channels, coherent production with prescribed weights, external phase in radians, ideal rotated flavor analyzer, Born rule and ℏ=1. A Gaussian packet around an energy-conserving line center is a model for source momentum spread. Event order and phase actions are supplied; no lifetime, PMNS parameters, Standard Model vertex, material length scale or G is derived. Mass splittings are enlarged to resolve the mechanism.

The tested observation could falsify the rule with any absolute residual above 0.01. The outcome establishes instrument-level transfer conditional on the specified preparation and dynamics. A physical observation requires an apparatus realizing these operations. Next comparison: Compare the joint threshold/flavor clicks with the product of their marginal rates.

![Observed, candidate and rival readings on the eight settings](figure.svg)

[Signed scores and independent benchmark](scores.csv) · [Trial ledger](trial-ledger.csv) · [Frozen numerical forecasts](forecasts.json) · [Pre-score protocol](protocol.md)

Scoped pre-score commit: `4e168294a9248819ac9482fe723017de096cecbb`.
