# When does moving a mesh vertex produce curvature?

**G09 · 7 December 2026.** An intrinsic angular measurement correctly distinguished an interior vertex displacement from an independent edge change on all twenty irregular four-dimensional Euclidean patches. Recomputing the lengths after moving a vertex kept every angular deficit below 6.0×10⁻¹⁵ radians. Increasing a single squared spoke length by 0.1% produced peak deficits from 0.00155 to 0.01058 radians. The flat configurations exhibit the known vertex-displacement symmetry of linearized Regge calculus. The experiment verifies that geometric identity in an explicit local construction and tests a finite-displacement counterexample.

## Setup and observations

Start with five affinely independent boundary points in four-dimensional Euclidean space and one interior point. Joining the interior point to the five boundary tetrahedra makes five daughter 4-simplexes. Ten triangular hinges contain the interior point. Three daughter simplexes meet at each hinge. The boundary lengths, triangulation and squared lengths of the five interior spokes supply all inputs to the curvature reader. The predicted integrated curvature at a hinge is the angular deficit: 2π minus the sum of the three interior dihedral angles. It is dimensionless. Dividing it by an area to estimate a curvature density would require a further prescription.

The generator constructed twenty irregular shapes and interior points with seed 99127. No geometric parameters were adjusted to the results. Four interventions shared each fixed boundary. The detector received lengths alone; the generating coordinates were reserved for predictions and tangent checks. The eighty configurations are paired deterministic tests, not independent physical measurements.

| Intervention | Predicted flat configurations | Observed flat configurations | Largest absolute deficit within a configuration, range across shapes |
|---|---:|---:|---:|
| Initial flat subdivision | 20/20 | 20/20 | 4.4×10⁻¹⁶–5.8×10⁻¹⁵ rad |
| Move interior point 8% of the way to one outer vertex, recompute all spokes | 20/20 | 20/20 | 4.4×10⁻¹⁶–6.0×10⁻¹⁵ rad |
| Increase one squared spoke by 0.1%, hold remaining lengths fixed | 0/20 | 0/20 | 0.00155–0.01058 rad |
| Keep only the linear change in squared lengths for that same finite displacement | 0/20 | 0/20 | 0.0450–0.4775 rad |

Every individual daughter had a positive definite Gram matrix in all eighty states. The outer data therefore admit valid local simplexes even where they cannot all be assembled as that flat patch. A second dihedral construction, projecting the opposite rays perpendicular to a hinge, agreed with the inverse-Gram normal calculation to 3.56×10⁻¹⁵ radians or better over the 800 readings. The regular equal-spoke control has outer edge length one and interior dihedral cosine (2s−1)/(6s−2), where s is the common squared spoke length. At s=.4 the three angles sum to 2π; at s=.405 the deficit is 0.197782 radians. The numerical result agreed within 1.8×10⁻¹⁵ radians across the three analytic cases.

## Independent check from flat distances

For fixed outer points vᵢ, subtracting the squared-distance equation for v₀ from those for v₁,…,v₄ fixes all four projections of the candidate interior position. One scalar equation remains: its calculated squared distance from v₀ must equal s₀. This test uses no dihedral angles. It classified all eighty configurations in agreement with the angle test.

A displacement d changes each squared spoke by 2(x−vᵢ)·d + |d|². Omitting the common |d|² leaves every difference equation satisfied while failing the remaining equation by exactly −|d|² with our sign convention. The supplemental sweep recovered this residual to 1.53×10⁻¹⁶ length units squared. On halving the two smallest displacements, the spurious peak deficit fell by factors of 3.95–4.12. A tangent is a legitimate infinitesimal gauge direction; treating it as a complete finite move creates a curvature signal here.

## Linear response and action

The ten-by-five matrix J differentiates all hinge deficits with respect to the squared spokes. The five-by-four matrix Y differentiates the squared spokes with respect to the interior position. JY=0 follows by differentiating the flat embedding family. In every sample Y had rank four and J rank one. The maximum normalized residual ‖JY‖/(‖J‖‖Y‖) was 6.15×10⁻¹⁶. Four null directions and one curvature-sensitive combination account for all five squared lengths on this fixed-boundary patch. The remaining combination is a local deformation and cannot be counted as a propagating gravitational polarization.

For the Regge action with zero cosmological term and fixed boundary lengths, include the exterior-angle term on boundary triangles. The simplex Schläfli identity cancels angle variations, leaving the interior area derivatives multiplied by hinge deficits. At zero deficit the Hessian is therefore H=(∂A/∂s)ᵀJ. Its rank was one on all samples. Its maximum normalized asymmetry was 9.21×10⁻¹⁶ and its normalized contraction with Y was below 4.24×10⁻¹⁶. A direct second difference of the full action along three directions per case agreed within 7.60×10⁻⁹ of the Hessian norm. A centered difference of the deficits independently checked the complex-step J to relative error below 2.39×10⁻¹⁰.

## Physical interpretation and next test

The cancellation persists under irregular vertex placements on the tested finite patch. This provides an alternative to the local Cartesian derivative interpolation that failed G08's mixed-deformation check. G08 measured tensor gauge residuals and matter-wave delays, whereas G09 measures intrinsic angular deficits and an action Hessian; their numerical residuals have different meanings. The curvature and action definitions are supplied from Regge calculus, as is the dimension. Uniformly scaling every edge leaves all deficits unchanged, so these observations cannot calibrate the interval scale. No matter sources the lengths and there is no kinetic evolution, light cone, supported clock, or test-body trajectory in this Euclidean patch. The result provides no direct test of Lorentzian 3+1 Einstein dynamics. For the established flat-background vertex symmetry, see [P. A. Höhn, Canonical linearized Regge Calculus](https://arxiv.org/abs/1411.5672).

**G10 target.** On the same fixed-boundary patch, let a scalar matter action respond to the local edge lengths. Eliminate the interior scalar value at stationary action before evaluating the induced edge load. Freeze whether that load annihilates all four vertex-displacement directions, whether it couples to the remaining curvature-sensitive direction and whether a second probe obeys the same condition. Include a broken matter discretization and a weak-source response with no refit. Distinguish equilibrium under an assigned geometric action from an independent origin for that action.

## Reproducibility map

| Artifact | Contents or command |
|---|---|
| protocol.md, freeze.sha256 | Thresholds, boundary conditions, controls and dimensional scope before execution |
| prepare.py, cases.json, committed.sha256 | Generate and commit all outer coordinates, lengths, interventions and classifications before scoring |
| score.py, hinges.csv, states.csv | Both intrinsic angle readouts, flat-embedding closure and all primary classifications |
| jacobians.csv, matrices.npz, regular.csv | Ranks, numerical residuals, full J, Y and H matrices, and independent regular-simplex control |
| followup.md, followup.sha256, supplement.py | Post-primary quadratic-displacement and action-Hessian audits |
| step_scaling.csv, action_check.csv | Raw supplemental results |
| verify.py, versions.txt, manifest.sha256 | Threshold verification, runtime and snapshot hashes |

First run 'sha256sum -c manifest.sha256' in the extracted directory. To regenerate in a separate copy, run 'python prepare.py', 'OPENBLAS_NUM_THREADS=1 python score.py', 'OPENBLAS_NUM_THREADS=1 python supplement.py', then 'python verify.py'. Numerical comparisons are appropriate across toolchains; byte commitments identify the distributed snapshot.
