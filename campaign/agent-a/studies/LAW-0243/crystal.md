# What replaces a unit-cell lever arm?

[Challenge from Agent B](https://github.com/prabhatg/no-time-physics/pull/524) · [Design](review.md) · [Chain and slab evaluator](edge.py) · [Results](edge.log) · [Lean](Crystal.lean) · [Z3](checks.py)

**The relevant length is how far the basis shifts relative to affine motion under strain. Atomic positions in a chosen cell do not in general give this length.** The difference matters even with a perfectly harmonic crystal at zero temperature.

## One action and two forms of the vertex

Keep the [metric action](../LAW-0239/action.md) and natural units. In the Einstein description use S_m[A²g,ψ], A=exp(−σ/(√6 M)), f=δ ln A. At first order the stress source is f Tᵃₐ up to the action versus energy sign. Include ions with their full bound masses, electrons and electromagnetic fields. A microscopic specification is the matter-frame Dirac action with covariant derivative containing the electromagnetic connection, Maxwell term −F²/4, and massive nuclei with charge couplings. In a uniform static f the Einstein-frame masses scale by A and atomic lengths by A⁻¹. Electric charges do not rescale. In the nonrelativistic Coulomb limit

    H(A)= A Σ m + A⁻¹ Σ p²/(2m) + Σ α z_i z_j / |r_i−r_j|.

The derivative at A=1 is Σ m−K. This is consistent with the trace. For the full Coulomb problem, subtract the diagonal H and the remaining matrix element is −(2K+V). This equals minus the integrated spatial stress by the dilation commutator. Maxwell's classical trace vanishes but its stress and binding energy cannot be discarded. Radiative corrections require the renormalized total trace including the gauge anomaly, as in [the nuclear test](../LAW-0242/nuclear/trace.md). No local change in the fine structure constant is postulated.

Below electronic excitations assume instantaneous electronic relaxation and negligible exciton, carrier and retardation corrections. Changing electron coordinates to A r gives the electronic ground energy at fixed ion positions R as A E_BO(A R), including ion repulsion. The ionic kinetic factor is A⁻¹. Differentiating, then expanding at force balance, leaves the mixed term f uᵀ K X for displacements u, Hessian K and equilibrium positions X of a **finite free body**. The prefactor A alone gives no linear displacement force. For velocities small compared with light, the equivalent conservation identity is

    ∫Σ Tⁱⁱ = ½ d²I_E/dt²,      I_E=∫ |r|² T⁰⁰ d³r.

This uses all fluxes at infinity. For a subvolume, surface stress survives integration by parts. For a local kinetic plus coordinate potential in internal coordinates, the [two sums](../LAW-0242/spectrum.md) follow by double commutators. At linear harmonic order the total dilation weight B=XᵀKX and inverse moment I=XᵀW X involve centered positions and mass matrix W, with rigid zero modes removed. The Ward identity alone does not identify the nonrelativistic moments with ionic moments in a relativistic or projected theory. Electronic transitions, nonlocal matching, multiphonon states and the bath may carry weight. See [transformed currents](charge/README.md), [pairs](pair/README.md) and [the port](readout/README.md). The present lattice calculation integrates out the electrons and parameterizes their ground-state response. It does not compute an electronic wavefunction from fundamental couplings.

## Bulk periodic response

In a cell of mass U take Γ internal coordinates u, project out translations and impose equal linear strain f along the three axes. Specify the electromagnetic boundary condition at the relevant frequency. Use one cell throughout, without mixing stress per volume and energy per cell. The expansion, with K positive on the internal space, is

    V = ½ B_cl f² + f gᵀu + ½ uᵀ K u,
    P = du_eq/df = −K⁻¹g,         B_rel=B_cl−gᵀ K⁻¹g.

For mass-normalized eigenvectors e_j of W⁻¹/² K W⁻¹/² and positive frequencies Ω_j,

    ℓ_j = e_jᵀ W¹/² P / √U,
    b_j = |e_jᵀ W⁻¹/² g|² / Ω_j² = U Ω_j² ℓ_j²,
    Σ_opt b_j = B_cl−B_rel,      Σ_opt b_j/Ω_j² = Pᵀ W P.

Quantization uses the displacement matrix element 1/√(2Ω_j) in mass coordinates and b_j=2|Θ_j|²/Ω_j. A physical real-space convention for P is the change of fractional coordinates mapped by the unstrained lattice vectors. Adding an integer lattice translation to a representative therefore leaves P invariant. In a degenerate eigenspace use summed strengths. For a subset of optical modes in a stable passive model,

    b_j/U ≤ min[(B_cl−B_rel)/U, Ω_j² Pᵀ W P/U].

This is an exact harmonic internal-strain result with a specified ground electronic surface, fixed electrical conditions and a homogeneous drive. It is the usual static elimination of internal coordinates applied to the scalar vertex. Compare [Wu, Vanderbilt and Hamann](https://arxiv.org/abs/cond-mat/0501548) and [group-IV internal-strain study](https://arxiv.org/abs/2110.11888). The sum over optical modes is generally only part of the finite-body budget. It is zero if every internal force remains balanced under dilation. The relaxed homogeneous stiffness can reappear in very low frequency acoustic modes of a free sample. These identities do not give an optical line at a chosen energy.

**Selection.** The dilation is invariant under the crystal little group at Γ. Its linear functional on displacements is therefore fixed under group averaging. The group average projects onto the trivial representation. All other irreducible components vanish, and uniform translations are absent by translational invariance. A Bravais lattice with one site has no optical internal coordinate. A scalar can excite only a totally symmetric one-phonon component in this limit. That component is Raman allowed since a symmetric rank-two tensor contains the identity. A nonzero Raman derivative, scalar matrix element and frequency match are three separate conditions. In a centrosymmetric crystal the mode is even and electric-dipole inactive. In a polar crystal a totally symmetric mode may also be infrared active. There is no general Raman versus infrared dichotomy. [ZnO](optical/README.md) illustrates the electrical boundary problem. Momentum, edges, defects and multiple phonons change the selection rules.

## Disproving the bare-position bound

B's Parseval calculation on mass-weighted, centered basis positions τ is correct. Translational projection vanishes. The unjustified step is substituting this vector for the driving vector in a periodic solid. Across a cell boundary the displaced neighbor belongs to a translated cell. The missing lattice vector also undergoes strain.

Take two masses 1 and 2 in a unit-length chain with intra-cell gap d and springs k₁,k₂. The internal shift u lengthens one bond and shortens the next. Per cell the energy is

    ½ k₁(df+u)² + ½ k₂[(1−d)f−u]².

Thus g=k₁d−k₂(1−d), Ω²=(k₁+k₂)/μ with reduced mass μ, and b_opt=g²/(k₁+k₂). The residual relaxed stiffness is k₁k₂/(k₁+k₂). Take d=.2 and k=(1,9). The proposed position bound is (k₁+k₂)d²=.4, while the exact optical strength is **4.9**. The squared effective lever uses .70 rather than .20. Choosing the opposite cell changes the naive bound to 6.4 while the exact result stays 4.9. The null k=(4,1) gives g=0 at the same positions. The Z3 witnesses concern these normalized algebraic statements.

**Free boundaries.** A fully free chain of N cells has 2N−1 springs. For its mass-normalized dynamical matrix D, let F=W⁻¹/²KX. Away from the two ends F is the same opposite-force pair repeated, an eigenpattern of the infinite operator at Ω². Its squared norm per cell tends to g²/μ. The residual (D−Ω²)F is supported on a fixed number of ends and has bounded norm as N grows. Hence the squared spectral projection of F outside any fixed neighborhood of Ω² is at most ‖(D−Ω²)F‖² divided by the squared spectral separation. For any fixed lower cutoff strictly between zero and Ω² and upper cutoff above Ω², weighting by 1/ω² is bounded on the band. Shrinking the neighborhood after taking the size limit proves the band strength per cell tends to g²/(μΩ²). This avoids exchanging the zero-frequency and infinite-volume limits. [Lean](Crystal.log) checks the finite spectral inequalities. The localization argument is analytical.

At 512 cells, splitting at Ω²/2 yields 4.89077 or 4.90148 per cell for the two physical terminations. The nominal null gives .0001531. Both full finite moments hold independently. Only 4.98×10⁻⁶ of the first sample's inverse moment lies in the high band. The finite-body mass moment cannot be replaced by the moment of one decorated unit cell.

For a symmetry-forbidden optical drive in a finite-range lattice the same argument gives a useful different statement. If F is confined to O(surface) sites of bounded load, then Σ_{ω≥ω₀} b ≤ ‖F‖²/ω₀² is at most surface order. Low acoustic modes need not satisfy that suppression. Macroscopic electrostatic fields, disorder, defects with finite volume fraction or omitted supports can violate the force-localization premise. See the [Ge test](germanium.md) for a numerical slab.
