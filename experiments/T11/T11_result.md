# T11 · Two probe readings from one arrival distribution

Both material probes could read approximately the same externally selected duration on three simulated routes. The largest error in predicting B's complex reading from A in a narrow gate was **0.00006663**. With full collection, both probes on every route fell far inside the circle traced by a sharp duration. A separate calculation with the probes removed predicted the phase and population of both materials from the same distribution of arrival times on each route. The maximum complex error across all twelve readings was **7.84 × 10⁻¹²**. [Frozen protocol](T11_protocol.md) · [Raw readings](readings.csv) · [Independent predictions](spinless_moments.csv)

## What the probes read

Each launch carried one excitation, initially in the source S. Separate runs exposed either A or B to the source at every site, with equal strength at all sites for a given material. There is no third excited state in either run. A local analyzer at collection measured the excited fraction P and the signed source-relative coherence Q on repeated preparations. Together these give a dimensionless complex reading C = (1−2P) + iQ. At rest, holding the source and probe together for a known duration u gives P = sin²(gu) and Q = sin(2gu) in units J = ℏ = 1. This gives the sharp-duration circle |C| = 1 for every u, including every possible phase winding.

An isolated exposure of 0.25 ℏ/J separately recovered g_A/J = 2/3 and g_B/J = 1 from the two measured phases. The isolated preparations at known durations 0, 1 and 3 reproduced the calibrated complex readings within 2 × 10⁻¹⁵. Those external holds set the time scale. [Calibration and held-out exposures](calibration.csv)

| Interior sites on upper/lower arms | Narrow-gate fraction per launch | A-to-B error in narrow gate | Full deposited fraction | Full A radius | Full B radius |
|---|---:|---:|---:|---:|---:|
| 2 / 2 | 0.00104131 | 0.00006663 | 1.000 | 0.18569 | 0.35395 |
| 2 / 3 | 0.00027936 | 0.00006663 | 0.500 | 0.25190 | 0.32089 |
| 3 / 4 | 0.00001987 | 0.00006659 | 0.500 | 0.44441 | 0.13064 |

The externally selected gate [0.99, 1.01] ℏ/J admits 0.0020%–0.1041% of launches. It also identifies the branch for A's inferred duration. Its three inferred durations ranged from 1.000157 to 1.000236 ℏ/J. Each predicted the complex B reading within the frozen 0.001 tolerance. Across the full ensembles the observed radii span 0.131–0.444. Their distance from the circle provides a lower bound on error for any sharp duration and any branch. In particular, B on the 3 / 4 route requires an error of at least 0.869 for every sharp-duration prediction. The negative principal-branch value for A in the full 3 / 4 case is a wrapped phase estimator. Positive duration estimates on other branches give the same radius obstruction. [Single-duration predictions](single_duration.csv) · [Figure and axes](T11_clock_readings.svg)

## What predicts both readings

The experiment deliberately makes the spatial hopping and the internal exchange factorize. For any material j, just before collection the internal vector at the port is proportional to (cos(g_j t), −i sin(g_j t)). The arrival weight is identical for either material because the sink responds equally to both internal states. Let w(t) be the arrival current for a spinless particle on the same route, and G the collection gate. Integrating the unnormalized conditional density gives

$$
C_j(G) = \frac{\int_G w(t)\exp(2 i g_j t)\,dt}{\int_G w(t)\,dt}.
$$

The numerical benchmark propagated the spinless particle in a separate cycle basis and quadrature-integrated its port current. It predicted the full two-state Lyapunov results including the conditional reading on the route with the smallest gate acceptance. The largest remaining bright mass when truncating a full spinless integral was below 9.7 × 10⁻¹⁴ per launch. The full shortfall of 0.5 on unequal arms comes from reflection-odd states with zero amplitude at the port. The localized launch has equal even and odd weights unless it lies at the site opposite the port. Equal arms place the launch at that opposite site, and full delivery follows. [Spinless current integrals by time bin](arrival_bins.csv) · [95 scored checks](checks.csv)

A supplemental algebra check asks Z3 whether a strictly positive two-point mixture of distinct unit-circle readings can have radius at least one. Z3 returned `unsat`. This verifies the elementary two-point obstruction over exact real numbers. The continuous distribution calculation, floating-point scores and microscopic dynamics are separate evidence. Equal readings at different times can also occur at whole-cycle phase differences. [Exact solver query](mixture.smt2) · [Solver replay](formal_check.py)

## Interpretation

The same distribution can predict both probes even when a single interval fails. The prediction relied on separate runs, identical spatial transport, uniform exposure, an internal-state-blind sink and a time standard for calibration. T06 instead placed A and B at distinct sites in the same finite-excitation preparation. Removing the probes and computing an arrival distribution is predictive here because the Hamiltonian factorizes. The two observed complex moments alone do not determine that distribution. The graph, J, ℏ, the time generator, irreversible detector and the narrow gate are supplied. This experiment establishes a positive operational limit for the clocks and a failure of a single sharp interval for full collection within that apparatus. A physical clock, independent of the evaluator, would have to select the exposure or record an encounter to extend the result to the project's emergence hypothesis.
