# The target state and the ion reconstruction

## Match the preparation convention before testing a clock

Use the open isotropic spin-½ antiferromagnet H=Σ h_j, h_j=S_j·S_{j+1}, S=σ/2. With 51 sites the target is a doublet. We compute its S_z=+½ member and apply the same global spin-flip average as [Joshi et al., supplement II, Eq. 10](https://doi.org/10.1038/s41586-023-06768-0) and [Appendix E of the preprint](https://arxiv.org/abs/2306.00057). For a region A the comparison state is (ρ_A + X_A ρ_A X_A)/2. Averaging precedes taking the entropy. A pure-member control tests sensitivity to this choice. The invariant bond moments are identical in either case.

[TeNPy](https://scipost.org/SciPostPhysCodeb.41) optimizes a finite matrix-product state from an alternating product state in one magnetization sector by two-site density-matrix renormalization (DMRG). We contract right-canonical tensors with the left Schmidt coefficients, group interval strings by S_z and diagonalize both the ordinary and spin-averaged reduced density matrices within each block. The pure and mixed entropies have no fitted temperature or velocity. An exact nine-site check compares the energy and the mixed six-site entropy to independent dense diagonalization within 10⁻⁹. A direct TeNPy reduced-matrix check at 51 sites independently tests the block contraction at L=6. This is a numerical reference for the exact Hamiltonian with convergence checks, not a proof of the global fidelity.

## Two different comparisons

For the Figure 2 local profiles use sites 18 through 17+L inclusive, one-based. The edge data's final bond 50 joins the last two sites. Compare the exact-target moments b_j=⟨h_j⟩ to the same moments in the released local Gibbs model. Separately project the target onto the entire local Gibbs family by minimizing

    D(ρ_A || exp(−K)/Z) = log Z + Σ β_j b_j − S(ρ_A),   K=Σ β_j h_j.

The derivative is b_j−⟨h_j⟩_β. The Hessian is the positive Kubo–Mori covariance. No nontrivial linear combination of these bonds is scalar (orthogonal traceless Pauli strings), so a stationary point is unique. Solve by BFGS with block eigendecomposition using h_j=SWAP_j/2−I/4. The projection entropy minus the input entropy gives the residual relative entropy when the moments are matched. This is an information projection. Joshi's original fitting criterion uses Pauli probabilities and a noise channel, so a β mismatch can reflect estimator or state differences. The one-dimensional line comparator instead matches Σ j(L−j)b_j/L. It should be distinguished from the coefficient-space weighted fits.

For Figure 1 select all 17 entries of length 12 in GSExpdata, and verify their mean against GSExpAvg. The paper describes 27 central ions but that would give 16 windows. We therefore use 17 contiguous windows with starts 12…28, or equivalently their reflection 13…29, and compare the central 16 as a sensitivity test. The array cells are not a reliable list of site labels. Do not divide the across-window spread by √17. At N=39 and 63 shift the starts by (N−51)/2 to preserve center offset and parity. The target remains N=51.

## Results and what can fail

**The preregistered preparation check fails for the released reconstruction.** The 17-window average is 1.085527 nats, compared with 1.578360 for the target. The .492832 difference exceeds .05 nat and the χ=48 to 80 numerical drift .00000169. The released maximum 1.161644 lies below the target minimum 1.524319. Restricting the target to the central 16 gives 1.576062. Keeping a pure member gives a 17-window mean of 1.419127. The discrepancy survives both changes. This is a size-of-effect gate. It supplies neither a sampling p-value nor a separation of physical preparation error from reconstruction bias.

|N at χ=80|Mean mixed S, 17 windows|Line θ/v from target moment, L=12|
|---:|---:|---:|
|39|1.577375|3.839338|
|51|1.578360|3.901169|
|63|1.575957|3.933198|
|Linear fit in 1/N, intercept|1.574870|4.088246|
|Linear fit in 1/N², intercept|1.576180|3.990743|

These short extrapolations test sensitivity to the assumed approach to large sizes. Their spread is not a statistical confidence interval. In particular the entropy is non-monotone and logarithmic corrections are possible. The extrapolation is at fixed interval length. Lattice errors can remain.

|Figure 2 L|Mixed target S|Target local Gibbs S|Ion local Gibbs S|Linearized diagonal SE on last column|Target line θ/v|
|---:|---:|---:|---:|---:|---:|
|6|1.36527|1.36646|1.23729|.03918|3.89536|
|8|1.46078|1.46227|1.18809|.05349|3.90248|
|10|1.53565|1.53758|1.14178|.09843|3.90383|
|12|1.59750|1.60017|1.11892|.10589|3.90117|

No target bond error after moment matching exceeds 2×10⁻⁹ in the archived fit. At L=12 the target center coefficient is 11.67759. The target local-family entropy excess is .002671 nat, much smaller than the .478582 target-minus-ion difference. A stronger diagnostic is D(target || fitted ions) = S_ion − S_target + β_ion·(b_target−b_ion) = .24061 nat at the archived coefficients. None of these comparisons treats an inferred Gibbs density as a directly sampled eigenvalue spectrum.

[Bond check](target.log). At L=12 the mean absolute moment difference is .01458 and no individual discrepancy exceeds one diagonal propagated standard error. Bond 23 is −.44959 in the target versus −.48473 ± .03675 under independent input errors. Central differences of step 10⁻⁴ propagate the reported β marginal errors through Gibbs exponentiation. The derivative identity dS=β·db and response symmetry are checked numerically. The sum of absolute derivative-weighted error bars bounds the linearized standard error for arbitrary correlations. For entropy this is .34750 nat, compared with .10589 assuming independence. The errors are conditional, ignore systematic bias, and are not a simultaneous test. Agreement of single-bond probes can coexist with a substantial reconstructed entropy deficit. An independent shot test and broader operator fits are needed before assigning the discrepancy solely to preparation.

## Replay

Run python target.py to render [the summary](target.log) using [the archived numerical solution](target.json) and the published entropy array. Run python target.py --verify to regenerate the solutions and test every entry with absolute tolerances 3×10⁻⁵, or 3×10⁻⁴ for inverse-temperature coefficients. These cross-platform tolerances allow for an ill-conditioned inversion. They are not error estimates for the experiment. The --generate option writes a fresh target.json. Use the pinned dependencies and single-threaded BLAS. No stochastic trials enter this calculation.
