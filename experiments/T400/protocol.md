# T400 · Recoil information suppresses an inclusive flavor fringe

Scan the branch separation and analyzer phase after two-body emission. The rival assumes unit overlap for the unobserved recoil.

Selection rationale: G462 separated profiles with identical total refracting column by up to 0.328816 in the differential appearance count, while T398 could not see a two-layer reversal. Replace the hidden medium record with a recoil pointer and compare inclusive, conditional and coincidence instruments at the same emission.

## Rules, registered forecasts and failure conditions

For each allowed mass m solve M = √(p²+R²) + √(p²+m²) for the packet center p. The normalized source is √w |1〉g₁(p) + exp(iφ)√(1−w)|2〉g₂(p), w=0.64, with Gaussian momentum variance σ². The flavor analyzer projects onto cosβ |1〉+sinβ |2〉. The overlap is exp(−(p₁−p₂)²/(8σ²)). An even parity selection reflects momentum about the midpoint, while a threshold integrates only momenta above its specified edge.

T400 reads the inclusive rotated-flavor probability. G463 counts recoil above threshold; T401 reads the even-parity conditional flavor fraction; G464 counts joint positives per returned pair; T402 reads the conditional flavor fraction above threshold. Flavor reports one projection bit. The recoil detector records a momentum-threshold tag or, in T401, a coherent parity projection about a tuned midpoint. The parity analyzer and external flavor phase refer to an engineered interferometer. They are extra capabilities relative to an ordinary neutrino detector.

The eight fixture settings, calibration observation, solving branch, and units are in [inputs.json](inputs.json). Case 0 is a null or symmetry control; cases 1–7 make an intervention. All eight count in the score. Exact candidate and rival predictions are in [forecasts.json](forecasts.json). The comparison is deterministic and prospective within the synthetic model. The model-specific physical inputs have been deliberately made available to the benchmark. There are no fitted observational data or statistical p-values.

Each programmed profile issues 4,096 readouts. Multiples of 37 miss return. Among remaining identifiers multiples of 53 exhaust the record. Both masks are independent of the outcome. Returning records are a deterministic equal-weight quantile sample of the Born distribution for that profile. We retain counts for positive, accepted-negative, and vetoed readouts; conditional observables divide by accepted returns. The masks test accounting, and claim no rate of physical detector loss. Calibration is an analytic single-fixture ideal readout. We reject a predictive rule for this grid if any absolute forecast-minus-observed residual exceeds 0.01 probability units. An independent exact-to-candidate deviation above 1e-4 triggers a numerical review, including for conditional readings.

## Benchmark and assumptions

The forecast uses the analytic two-body momentum, Gaussian overlap exp(−Δp²/(8σ²)) and Gaussian tails. The benchmark solves conservation of total energy by bisection, constructs both momentum-space wavefunctions, and integrates masked intensities at 1,024 and 4,096 intervals to ten widths beyond the peaks. These solvers share a prepared state and measurement model.

One-dimensional outgoing positive-momentum bin, parent rest preparation, on-shell two-body relativistic energies for the line centers (c=1), Gaussian recoil wavefunctions of calibrated RMS width, prescribed mass eigenvalues, labeled orthogonal channels, coherent production with prescribed weights, external phase in radians, ideal rotated flavor analyzer, Born rule and ℏ=1. A Gaussian packet around an energy-conserving line center is a model for source momentum spread. Event order and phase actions are supplied; no lifetime, PMNS parameters, Standard Model vertex, material length scale or G is derived. Mass splittings are enlarged to resolve the mechanism.

## Relation to earlier work

The starting point is B137, with 95 original archives through B136 replayed and five B137 recalculations. [Akhmedov and Smirnov, Neutrino oscillations: Entanglement, energy-momentum conservation and QFT (2010)](https://arxiv.org/abs/1008.2077) supplies physical context; none of its numerical data were used to score these fixtures.
