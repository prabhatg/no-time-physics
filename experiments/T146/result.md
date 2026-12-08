# T146 · A route recorder and the classical common-phase test

Full local path marking restores the explicit classical mixture of locked single-history phases. All eight graph, fixture and output combinations satisfy the joint equality, with largest |C−A| of 3.34×10⁻¹⁶. With the recorder blank all eight exclude that mixture, even with a 0.01 independent correction to each complex reading. An intermediate recorder with pointer overlap 1/2 excludes the mixture in six of eight. Its largest joint discrepancy was 0.10071. Passing the tolerance does not, by itself, identify a realization.

On the three-arm network in the quadratic fixture the home yield changed from 0.38133 (no mark) through 0.35733 to 0.33333 (full mark). The ideal doublet read −0.65413 − 0.00539i after full marking, and the independent exchange quadrature gave the same result. Distinguishability changes both receipt selection and interference. The externally specified recorder and Born-rule readouts determine the scope of this result.

## Transfer and residual ambiguity

The three original junction counts fix θ=1.3818753 rad. The new loop yielded 216,316 selected plus, 83,063 selected minus, and 300,621 other records from 600,000 launches. With the known signed phase reference and |κ|<π/2, they give κ=0.461284 ± 0.001828 rad (one standard error). The alternate solution 2.680309 rad gives the identical loop expectation. A separate field shift χ when |E| reaches 2 also leaves all retained short counts unchanged. Numerical forecasts in `9acbe25` use the identical local records across five instruments.

| Actual fixture | Frozen candidate | Passed | Maximum error |
|---|---|---:|---:|
| quadratic | junction_only | 16/48 | 0.295843 |
| quadratic | quadratic | 48/48 | 0.003546 |
| quadratic | higher_flux | 18/48 | 0.312789 |
| quadratic | other_branch | 16/48 | 0.308204 |
| higher_flux | junction_only | 16/48 | 0.313808 |
| higher_flux | quadratic | 18/48 | 0.314679 |
| higher_flux | higher_flux | 48/48 | 0.005058 |
| higher_flux | other_branch | 18/48 | 0.409801 |

For `home_B` on the fork network under coherent, two indistinguishable calibrations imply a worst-world absolute error of at least **0.156640** (half the fixtures’ exact reading separation). The loop fixes one local phase coordinate within its stated branch. The higher-flux variation remains unobserved by both short instruments.

## Independent checks and coverage

Across 12 fixture and intervention cases, bond-by-bond propagation and final-field path contraction differed by at most 1e-15 at the generating parameters. These solvers share local operators. Capture plus tagged loss closed to 2×10⁻¹². Missed home returns ranged from 0.390728 to 0.666667 per original launch. The bidirectional rod takes one placement between home and the far pad on both graphs. The directed carrier takes two and three outward exchanges, then one further exchange on an actual return. The distinction follows from hardware orientation. No absolute length or time unit was measured.

[Registered assumptions](protocol.md) · [Every frozen prediction](predictions.csv) · [All misses and passes](scores.csv) · [Held readings](observations.csv) · [Output microrecords](fine.csv) · [Independent checks](checks.csv) · [Identifiability bounds](ambiguity.csv) · [Figure](figure.svg)
