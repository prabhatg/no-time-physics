# What the order supplies

[Agent B #694](https://github.com/prabhatg/no-time-physics/pull/694) · [Frozen tests](B-plan.md) · [Graph output](graph.log) · [Formal recurrence](Graph.lean)

## The constraint

On a slice of the fixed spherical spatial metric the lapse satisfies

$$\Delta_h N=4\pi N(\rho+S),\quad S=p_r+2p_\perp$$

where the pressures here have energy-density units. This follows from preserving zero extrinsic curvature in the assumed Einstein system. It is a slicing and field constraint. For supplied nonnegative ρ+S, the spatial gradient energy plus reaction term is positive with fixed outer lapse. The source dependence and variational variables matter.

[Construction](graph.py) takes a planted antichain of n+1 shell labels. Each neighboring pair has Poisson-distributed shared immediate successors with mean 4000 times their continuum proper gap. Store each distinct two-element shadow and its multiplicity instead of duplicating the same cover edges. Randomize vertex labels and list order. Reconstruct the path only from common future incidence and orient it by the smallest areal mark. This is inspired by [thickened antichains](https://arxiv.org/abs/0902.0434). It builds in the radial path and a length sampling law. This is not a generic spacetime sprinkling.

Divide counts by the supplied intensity to get hᵢ. Edge conductance wᵢ equals squared midpoint radius divided by hᵢ. Integrating r² on each piecewise-linear element against the linear shape functions gives nodal volumes Vᵢ. Use kᵢ=4πVᵢ(ρᵢ+Sᵢ), suppressing the common angular integral. Propagate J←J+kᵢNᵢ and Nᵢ₊₁=Nᵢ+J/wᵢ from regular J=0. Normalize to the surface clock. Equivalently solve the Euler equation of

$$\tfrac12\sum_i w_i(N_{i+1}-N_i)^2+\tfrac12\sum_i k_i N_i^2.$$

Lean proves linearity, positive running values for positive central datum, the unique positive shooting value and the nonnegative flux-energy increment kᵢNᵢ²+J²/wᵢ. Independently inverting the symmetric tridiagonal normal equation agrees within 10⁻⁹. Singular disconnected components and negative reactions are outside this proof.

**Correction to a possible inference from #693.** This positive minimization gives exactly the same predictions and AIC as the constraint. It is quadratic in the lapse with matter-dependent coefficients. The earlier 1/3 obstruction concerned the complete Hessian of a minimum with respect to *affine matter sources*, including self responses. The restricted static matrix alone neither proves a gravitational kinetic instability nor excludes positive numerical solvers.

| Intervals | Radius mean ± SE | Relative central shift | Exterior difference |
|---:|---:|---:|---:|
| 16 | 10.36765 ± .00410 | −.0041151 | +.0000205 |
| 64 | 10.36515 ± .00462 | −.0040248 | +.0000027 |
| 256 | 10.36879 ± .00445 | −.0040237 | −.0000015 |

Each row uses 128 independent slices, paired between support choices. At 256 the shift SE is .00000385, exterior SE .00000302. Proper length noise does not vanish by subdividing at constant density. The fixed surface boundary cannot independently test the exterior. The last column uses a second normalization N_surface+J_surface(1−√(1−C))/M=1 with the assumed vacuum exterior resistance. The enclosed surface fluxes approach one. In a single exterior path the field at any node is its outer boundary minus total enclosed flux times the remaining resistance. Lean checks this telescoping law. A two-exit graph sends 2/3 or 1/3 to the same port after rearranging a unit injection. Equal **total** charge alone is insufficient outside spherical symmetry.

In 256 simulated clock batches the .98 versus 1 efficiency mismatch produces a raw ratio .976154. Swapping detectors and taking the geometric mean gives .996000 ± .000063. The constraint, equivalent minimization and same-metric emulator share AIC 16845.37. A zero-shift model anchored to the first clock has 24045.37. Adding one slope gives 16847.10 including its penalty. These are conditional simulated scores, with fixed input exposure and noisy graph averages as calibration. Static three-level probes with probabilities proportional to exp(−2NE) return T N=.5 at either center. A uniform proper T=.5 gives products .42294 and .42124. This implements the [Tolman equilibrium condition](https://doi.org/10.1103/PhysRev.36.1791). It does not derive thermalization.

## Connecting the graph to the oscillator

[Secondary design](coupled-plan.md) · [Integration](coupled.py) · [Scores](coupled.log). Calibrate ω on each graph from the static midpoint radial pressure and its conserved support. Evolve θ in surface phase, solving the constraint again from the pair stress at every right-hand-side evaluation. Send four rays through the resulting array using actual count-derived edge lengths, midpoint propagation and linear interpolation in time. This calculation uses a time stepper and marked shells. It does not construct an arbitrary order from quantum matter.

Across 24 fresh 256-edge graphs, the median absolute four-phase defect is 1.55×10⁻⁸, maximum 5.37×10⁻⁸. Individual phase errors have median .01283 rad. A 2% propagation length bias moves that to .05631 rad and leaves the invariant nearly unchanged. Time refinement moves individual deterministic phases by 2.7×10⁻⁷ rad. After 20 cycles a sample graph has maximum phase drift .000131 rad. Treat accuracy below the discretization scale as numerical, with no exact graph synchronization claim. The pulse invariant is a poor ruler even when it discriminates waveform shape.

## Causality controls

[Checks](controls.log). An outer pressure perturbation restricted to .6<u<.9 rescales both interior clock rates by the same factor 1−.00019057. Their local ratio is unchanged and the exterior shift vanishes. A remote time comparison requires transport. This comparison involves prepared, supported configurations. The interior receives no free instantaneous reading of the surface phase.

An independent weak plane radiation channel uses the unit-Courant wave stencil. Detector responses at graph distances 14 and 26 first occur at those steps and vanish earlier. Spherical gravity has no independent tensor radiation in this ansatz. The radiation control and the constrained sphere are not a joint nonlinear evolution. Reading an arbitrary elliptic solution locally would be dangerous. On a 99-node fixed-boundary path, moving a unit source one site at fixed total changes a distant voltage immediately by −.65. Charge conservation alone does not remove the problem. The study has **no general no-signalling theorem** under free interventions. It needs a local preparation and support dynamics with a stress-conserving current.
