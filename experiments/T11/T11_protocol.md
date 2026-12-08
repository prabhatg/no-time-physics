# T11 · Do two uniformly coupled probes read one interval or an arrival distribution?

Frozen before scoring on 8 December 2026. This is a numerical experiment. The specified routes, gates, calibration, predictions, comparisons and thresholds below are the input.

## Preparation and observables

Use the T06 two-arm hopping graph with one source junction, one port, two internally disjoint paths, real nearest-neighbor hopping −J, and an initially localized launch. Internal labels on the paths are replaced by the same material exchange at EVERY position, including both junctions. On each independent run prepare either A or B in its ground state and the source in its excited state. The only internal states are S and j. The spatially uniform exchange is g_j times the Pauli X operator, with g_A/J = 2/3 and g_B/J = 1. An irreversible, internal-state-blind port has rate κ = J/ℏ. Use J = ℏ = 1 in the numerical generator. Trace over the detection time inside each gate and over the inaccessible excitation in the other run. No single event measures both probes.

Measure the conditional excited fraction P, the signed quadrature Q = −2 Im ρ[j,S], and the in-phase population difference Z = 1−2P. Form C = Z + iQ. Retain the complementary exchange quadrature 2 Re ρ[j,S] and the unnormalized density entries. For an isolated material held for known duration u, C = exp(2 i g_j u). Calibrate each rate independently from its measured phase at u = 1/4 in units ℏ/J, using the principal branch and g_j ∈ (0,2J). Test both rates on held-out isolated exposures u=0, 1, and 3. No transport outcomes set any parameter.

## Held-out transport and falsifiers

For each route the numbers below count interior sites on its two arms. Use (2,2), (2,3) and (3,4), with the spatial geometry prescribed. Simulate two collection schemes for each route:

- Narrow gate [0.99,1.01] in units ℏ/J. Infer t_A = Arg(C_A)/(2 g_A) on the branch fixed by the known gate. Predict B as exp(2 i g_B t_A). Predict absolute complex error below 0.001 and same bound on the radius loss of either probe for every route. Require positive detected probability above 1e−8 in each narrow gate. This is the positive-control approximation to a sharp duration.
- Full collection [0,∞) of port-visible amplitude. Record escaped and trapped launch mass separately. Predict both probes on at least two of three routes have 1−|C| above 0.10, ruling out ANY one sharp duration for these probes under this calibrated exchange law. Also record the principal-branch A-phase prediction for B, but the radius test is independent of all choices of winding.

The alternative prediction uses a separate spinless calculation of w(t) = κ |⟨port|exp(K₀t)|source⟩|². Without any probe-route calibration, predict C_j as the w-weighted gate average of exp(2 i g_j t). Score both complex predictions against the full two-state collected density for each route/gate (absolute error < 1e−8). This comparison can fail if exchange backreacts on transport or if coupling is nonuniform. Report route and gate separately. Also require probe-independent deposited mass within 1e−9, normalization against escaped plus trapped mass for full collection within 1e−9, conditional density positivity within 1e−9 and |2 Re ρ[j,S]| below 1e−9. The isolated tests require absolute error < 1e−10. A zero-exchange control on the asymmetric (2,3) route must give |C−1| < 1e−9.

## Independent computation and scope

Fit the rest calibration from a two-level matrix exponential. Assemble the full position-plus-internal generator in the site basis, solve the stable projected Lyapunov equation, and difference the propagated tails for a finite gate. Separately construct the spinless cycle in path order, directly propagate the state by matrix exponentials and integrate the arrival current by Gauss–Legendre quadrature. Compare 12- and 20-node quadratures over intervals of width at most one and bound the missing infinite tail by the remaining visible mass (< 1e−12). Cross-check complex moments/refinements within 1e−9. Publish finite-gate densities and spinless moments with deterministic inputs and no random seeds.

The externally supplied gate, conventional time-dependent generator, linear spin exchange, ideal sink, graph adjacency, scales J and ℏ, and rest-time standard enter the benchmark. A successful narrow prediction is limited to the selected ensemble. Two complex moments generally do not identify a distribution uniquely. No conclusion about a fundamental time or emergent distance is scored.
