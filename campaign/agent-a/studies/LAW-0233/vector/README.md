# Transverse modes on the radiation branch

[Protocol](plan.md) · [Evaluator](study.py) · [Outputs](study.log) · [Action](../../LAW-0230/gravity.md) · [Background](../../LAW-0232/nonlinear.md)

**Independent physical challenge.** All transverse kinetic coefficients are positive for positive lapses, positive kinetic shares, positive s and nonzero wave number on this branch. The high-frequency characteristics are real. There is no common light cone at the radiation witness. The right vector travels faster than right-sector light in the principal approximation. These conclusions are local properties of the quadratic equations. They do not test scalar stability, all-time mode growth, a UV completion or observability of a signal front.

## Link and kinetic terms

Use the parent expanding spatially flat metrics in 3+1 dimensions, −+++, hub lapse 1 and scale B, leaf lapse Nᵢ and scale aᵢ=B yᵢ. The shares in order L,C,R are p,r=1−2p,p. The two matter fields have homogeneous timelike gradients and actions proportional to X². There is no independent transverse vorticity. Work per real Fourier mode along z, using a unit spatial norm, hub proper time and c=1. Write the spatial metric as a² exp(h) with traceless h, and the ADM shift as dx+v dt. Use only the x component of v. For tensor polarization let h_xy=h_yx=H. For vector polarization use h_xz=h_zx=∂z E. The other polarizations follow by rotation. Neither irrotational matter action varies in these blocks, since the determinant is fixed and its background X depends only on the lapse. Scalar corrections to this parametrization at second order would multiply the background equations.

The spatial contribution to tr√(gᵢ⁻¹g_C) from relative shear u−v of the two spatial metrics is 2 cosh((u−v)/2)/yᵢ for the sheared two-plane. For pure shift difference d the time and x block contributes

    √[(1/Nᵢ+1/yᵢ)²−B²d²/Nᵢ²].

This follows from the trace and determinant of the block, with both background eigenvalues of the square root positive. The spatial and shift contributions are separate quadratic corrections to the same background. [SymPy](study.py) solves the square-root Sylvester equations through order two with both perturbations present. Their mixed term vanishes in the trace. Volume factors of both metrics are fixed. Multiplying by the negative link coefficient −M² p s Nᵢ aᵢ³ gives positive shift energy in the Lagrangian and negative relative shear energy there.

For either off-diagonal polarization the perturbed extrinsic curvature has a symmetric off-diagonal pair of entries (Ḣ or ∂z(Ė−v))/(2N) in the mixed matrix. The trace has no shear correction since the determinant is fixed and the shift is divergence-free. The spatial Einstein curvature after integration by parts gives −k²H²/(2a²) per tensor polarization and zero for the longitudinal-transverse spatial shear, which is an infinitesimal spatial coordinate transformation of a flat slice. These terms are multiplied by M²πNa³/2. Define

    C = diag(πᵢ aᵢ³/Nᵢ),      U = diag(Nᵢ/aᵢ),
    D X = (X_L−X_C, X_R−X_C),
    Pᵢ = p s Nᵢ yᵢ² B³,      Wᵢ = 2 p s yᵢ⁴ B⁵/(Nᵢ+yᵢ).

P and W are diagonal two-edge matrices. The Lagrangians per polarization, suppressing M²/4, are

    L_T = Ḣᵀ C Ḣ − Hᵀ(k² C U² + Dᵀ P D)H,
    L_V = k²(Ė−v)ᵀ C(Ė−v) + (Dv)ᵀ W(Dv) − k²(DE)ᵀ P(DE).

Here k is comoving. At k=0 only the common tensor lies in the kernel of DᵀPD. With a link cut another zero mode appears. The vector decomposition requires k≠0. Put q=DE and eliminate the shifts by stationary variation. The cost for a fixed DĖ−Dv is minimized over its common coordinate with induced matrix k²(DC⁻¹Dᵀ)⁻¹. Minimizing this and the shift penalty over Dv gives

    L_V,reduced = q̇ᵀ K q̇ − k² qᵀ P q,
    K = [W⁻¹+k⁻² D C⁻¹ Dᵀ]⁻¹.

The common vector coordinate has disappeared, leaving two dynamical relative vectors per polarization. K is positive definite. Z3 excludes a nonpositive determinant of K⁻¹ for positive entries and produces a negative-sign counterexample when positivity of an inverse shift coefficient is dropped. The numerical check also directly solves the original three-shift system with E_C=0. The reduced kinetic matrices agree to relative tolerance 10⁻⁸. At k→0 the factor K tends to zero for the displacement E. Finite wave-number positivity is not a uniform lower bound on this coefficient.

## Cone comparison

Measure speeds at an event in hub orthonormal units. Put wᵢ=Nᵢ/yᵢ. The tensor principal speeds are w_L, 1 and w_R. The vector principal squares follow from B²Pᵢ/Wᵢ,

    c²_V,i = wᵢ(1+wᵢ)/2.

This lies between wᵢ² and 1. The bracket is verified by Z3. Both vector and tensor sectors admit the common time slicing. A speed above a particular matter speed does not itself produce a closed causal curve. The faster tensor mode may have very little overlap with a local matter source at large k. A signal comparison must include excitation, propagation and reception amplitudes. In the flat equal control all principal speeds are one. At fixed coefficients the tensor mass squares in units of s are 0,1,1/r, and each vector polarization carries the latter two.

At the exact radiation witness y=(1,1.003), the [evaluator](study.py) independently differentiates the two hub-eliminated constraints with rational arithmetic, with the conserved reference loads changing as B⁻⁴. The inequalities wᵢ²<c²_V,i<1 are strict before rounding.

| Observer site | Tensor or matter speed in hub units | Vector speed in hub units | Vector / own light | Hub / own light |
|---|---:|---:|---:|---:|
| Left | .999999377640 | .999999533230 | 1.00000015559 | 1.00000062236 |
| Right | .988142298456 | .991102290496 | 1.00299551193 | 1.01199999389 |

For a consistency check, follow the reference radiation mixture by varying both conserved load parameters together, solving for the two log scale ratios and differentiating the constraints. The seven design points, from 10⁻⁴ to 10⁸ times the reference load, passed the sampled lapse, sign and two-step continuation tests. This is numerical evidence along a branch, with no claim of global uniqueness. Frozen squared phase speeds are generalized eigenvalues of (C U² + k⁻² DᵀPD,C) and (P,K) in instantaneous B=1 coordinates. The local variation of the background is ignored in this check.

**Failed target.** At physical wave number 100√s the maximum relative discrepancy from sorted principal speeds is 5.04×10⁻⁵ at the reference, larger than the left cone splitting. It reaches 1.092% at 10⁸ load and fails the 1% criterion. There H/√s≈6.17 and w_R≈.0265. Even the principal right-tensor frequency is below H, outside an adiabatic wave-packet interpretation. At the reference 100√s is about 363 μ, already near the [parent's conditional perturbative ceiling](../../LAW-0231/cutoff/README.md) of 425 μ in one weak channel. This ceiling is not a demonstrated validity window. Characteristic speed, finite-frequency phase speed and arrival speed are different observables. A real wave comparison is open.

Both duration and length enter through background metric coefficients. No autonomous clock or spacing unit is derived. A fundamental metric model reproducing the joint records remains viable. Test material vorticity, shear stress, source overlap and nonstationary propagation before extending this audit to observations.
