# T09 · When a common contact profile locks two probe readings

Frozen before calculating T09 scores. All inputs are deterministic. This test inherits the two-arm graph, hopping convention, basis S,A,B and absorbing reunion port of T06. Distinct arms are joined coherently at both ends. One initially localized carrier carries the excitation in S. All arm edges have hopping −J, J=1. The port extracts all three internal states with identical rate κ=1; the reported density matrix is conditioned on complete collection. Use dimensionless evaluator time Jt/ℏ, zero resonant energies and real exchange matrix elements.

## Calibration and competing predictions

Calibrate A and B on separate stationary, isolated two-level specimens, initialized in S. Bench settings supply g_A/J=2/3 and g_B/J=1. Numerically propagate at duration d=1/4; estimate each g as asin(Q)/(2d), where Q=−2 Im ρ[j,S]. The prior restriction 0<2g d<π/2 makes the inversion unique. Check at d=1/2 and 3/4 against the inferred sin(2g d), error below 1e−10. The preselected common ascending branch for interpreting route readings is 0 ≤ d ≤ π/(4 max(g_A,g_B)). Report a domain miss for incompatible A and never pick an extra cycle to repair a discrepancy. Infer d_A=asin(Q_A)/(2g_A), predict Q_B^rest=sin(2g_B d_A). This rule assumes that both single-probe responses transfer through the joint apparatus. In each isolated probe, Re ρ[j,S]=0, p_j=sin²(g_j d).

At graph site k both probes can exchange with S. The A and B amplitudes are g_A f_k and g_B f_k. In arm strings each digit gives twice f: 0→0, 1→1/2, 2→1, and both junctions have f=0. Initially the probe component orthogonal to (g_A,g_B) is empty. Predict Q_B^bright=(g_B/g_A)Q_A on every held-out route, plus the same ratio for 2 Re ρ[j,S] and its square for p_B/p_A. Test by subtracting multiples, including at zero. The strongest test is max absolute error across those three predictions below 1e−9. Preserve both quadratures and populations. Require at least one held-out proportional route with |Q_A|>0.15 and one on the calibrated branch with |Q_B−Q_B^rest|>0.001. A failure of either is retained.

## Held-out routes and controls

| Route | Upper arm | Lower arm | Local perturbation |
|---|---|---|---|
| blank | 00 | 000 | none |
| staggered | 20 | 012 | 0, −1/4, +1/4, +1 |
| repeated | 212 | 120 | 0, −1/4, +1/4, +1 |
| sparse | 020 | 0210 | 0, −1/4, +1/4, +1 |

For each perturbed route add δ g_B to the B contact at the last nonzero site on the lower arm only. Leave g_A and all other graph parameters fixed. Predict a violation |Q_B−(g_B/g_A)Q_A|>0.01 in at least one +1/4 case. Preserve all δ values and signs, including any insensitive geometries. The blank control must return all probe populations and coherences below 1e−9.

## Benchmarks and scope

Compare the full port density from the integrated Lyapunov balance with a separately assembled conventional propagator. Integrate the port flux using Gauss quadrature on [0,1] and doubling through evaluator duration 65536. Require agreement of each unnormalized complex entry to 1e−7, correct survival plus deposited probability to 1e−8, Hermiticity to 1e−9 and lowest density eigenvalue above −1e−9. Publish unnormalized density matrices, masses, both signed quadratures and populations, both route predictions and every threshold. The reduction is an algebraic symmetry of an assumed Hamiltonian and a probe-blind receiver. It supplies neither an external duration for the individual routes nor a derivation of ℏ, distance or fundamental time.
