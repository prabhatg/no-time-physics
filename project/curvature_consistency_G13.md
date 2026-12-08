# G13 · Does sourced curvature persist across matter discretizations?

**7 December 2026.** The piecewise linear and piecewise quadratic massive scalar models gave closely matching boundary matter readings, but their stationary geometries disagreed on curvature. None of the nine matched cases passed the frozen 10% criterion for integrated interior curvature or the individual hinge deficits. A supplemental comparison at the same vertex traced most of this discrepancy to the position each matter model selected.

## Frozen comparison

Reuse the first six G09 Euclidean 4-simplex patches, the same ten boundary lengths per patch, and the same two affine boundary scalar profiles from G12. The two scalar actions approximate the same massive stationary field, with mass squared one in the supplied length units. One uses piecewise linear basis functions (P1), and the other adds edge midpoint values and uses piecewise quadratic basis functions (P2). Boundary midpoint values are fixed by the same affine prescription. The Regge action, Newton coupling parameter, edge geometry and dimension are supplied system inputs. This comparison changes the polynomial approximation without changing the simplicial connectivity.

First search for zero derivative of the stationary scalar action along the flat vertex family. Start from four prescribed vertex positions using the same solver procedure. Seek the coupled Regge-plus-matter equilibrium in all five edge directions from each distinct admissible flat point. Test with couplings 0.0001 and 0.00005. Require the full residual norm divided by coupling and the unscaled matter force norm to be at most 1e-6. The geometry still has to stay interior by the frozen barycentric threshold. The trace of the on-shell matter action against a boundary profile change is a scalar response observable. We estimate it on the solved fixed geometry by perturbing the prescribed profile in the direction of the other profile. A second estimate uses exact polarization of the quadratic action. The perturbed profiles are held out of geometry selection.

The integrated interior curvature diagnostic is K = sum over the ten interior hinges of area times deficit. This omits the exterior-angle boundary term, whose contribution belongs to a different observable. The individual deficits compare corresponding labeled triangles. The relative discrepancy is the norm of the difference divided by the larger of the two norms. These are finite Euclidean patch observables, with explicit sensitivity to how the interior is sampled.

## Results

| Check | P1 | P2 |
|---|---:|---:|
| Admissible flat roots from all starts | 32/48 | 44/48 |
| Profile–patch pairs with at least one admissible flat root | 12/12 | 12/12 |
| Accepted coupled solutions at 0.0001 | 11/12 | 10/12 |
| Accepted coupled solutions at 0.00005 | 12/12 | 11/12 |

Each profile–patch pair returned one distinct admissible stationary vertex within the 1e-5 deduplication distance at each degree. The computed symmetric Hessians at these points had positive eigenvalues in all four directions. This tests local minima and search coverage from the frozen starts. Other stationary points elsewhere remain possible. Three rejected solutions at the primary coupling leave nine matched pairs. They are retained in the archive. Of the 20 branches accepted at both couplings, 19 kept curvature divided by coupling within 2%. The remaining branch differed by 2.035%.

| Observable in the nine accepted matched pairs at 0.0001 | Relative discrepancy |
|---|---:|
| Integrated interior curvature K | 10.00%–46.58% |
| Hinge-deficit vector | 18.27%–51.04% |
| Stationary scalar action | about 0.0007%–0.0012% |
| Scalar boundary response in the held-out direction | about 0.0005%–0.0150% |

The smallest integrated-curvature difference was 10.0008%, just beyond the threshold. The median was 17.62%. The two boundary response estimates agreed to 2.20e-12 absolute across all computed solutions. A close match of the scalar action or its boundary derivative thus failed to predict the curvature agreement at this resolution.

## Diagnostic at a shared vertex

After the primary comparison, freeze a second calculation. At each converged flat vertex, compute the linear normal response for both matter approximations from the same G09 Hessian. For unit normal n, nonzero eigenvalue h and matter force F, the first-order squared-edge displacement is −n(n·F)/h. The deficit slope is its image under the deficit Jacobian. Swapping only the degree at a fixed vertex changed the integrated curvature slopes by at most 0.192%. Changing the vertex at fixed degree changed the slopes by 10.68%–46.47%. The P1 and P2 selected flat vertices lay 0.0624–0.2067 apart in the supplied length units. The crossed calculations use the normal force even where the four tangent forces remain nonzero. Consequently the crossed cases diagnose sensitivity without asserting additional stationary solutions.

These results establish a discretization dependence for tested coarse Euclidean weak-source configurations. They cannot decide a continuum limit. Time signature, independent matter clocks and light propagation, equality of coupling across species, and the 3+1 Einstein field equations remain open. A stronger test should vary the geometric sampling through actual simplicial refinement, use common geometric and matter boundary observables, and compare their convergence before interpreting a local deficit as a universal sourced curvature.

## Reproducibility

The archive contains the G09 input cases (seed 99127), preserved commitment, the pre-run protocol, a separately frozen supplement, inherited geometry and scalar routines, four-start solver and crossed diagnostic, and all results. No new randomness. Run sha256sum -c manifest.sha256, then OPENBLAS_NUM_THREADS=1 python compare.py and OPENBLAS_NUM_THREADS=1 python decompose.py. There are 96 flat search rows, 48 coupled branch rows, nine matched pairs and 36 crossed entries. Primary outcomes and failed solves are preserved at their measured residuals.
