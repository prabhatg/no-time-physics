# Eliminate the remote clock from the measurement

[Design](plan.md) · [Correction](tensor.md) · [Computed fields](transfer.log) · [Algebra](Echo.lean) · [Independent checks](instrument.log) · [Detector cost](budget.md)

## From conserved stress to a local port

Use the [parent action and conventions](../LAW-0230/gravity.md) on the tuned flat branch, 3+1 dimensions, −+++, c=ℏ=μ=1. Treat linear fluctuations about a common rest frame with retarded outgoing boundary conditions, no incoming coherent signal and stationary separated sources. The source in each sector couples to its own metric only. Three stations on L and one target on site j occupy a line. The target lies R from station 1 and R+d, R+2d from stations 2 and 3. The local stations can exchange matter signals among themselves. Independent Maxwell fields remain distinct even when j=L. No material connection to the target is allowed.

Let f be a normalized stationary spatial profile. The small oscillating contribution of a symmetric trace-free quadrupole Q is

    T⁰⁰ = Qᵢⱼ ∂ᵢ∂ⱼ f / 2
    T⁰ⁱ = −Q̇ᵢⱼ ∂ⱼ f / 2
    Tⁱʲ = Q̈ᵢⱼ f / 2.

Its divergence, integrated mass and momentum vanish. It describes the linear variation around positive matter with supports, not a body made of signed densities. Twice integrating the minimal coupling hT/2 by parts gives the tidal coupling −Qᵢⱼ R₀ᵢ₀ⱼ/2 in the linear convention. The [dynamical quadrupole approach](https://arxiv.org/abs/2005.12286) motivates a localized oscillator. Its inertia, elasticity, axis and dissipation are inputs. We use the full linear curvature with the massive trace term. A vacuum GR Weyl replacement is unwarranted for those exchanges.

For the plus mode take Qxx=−Qyy=Q and for cross take Qxy=Qyx=Q. For unit plus amplitudes the conserved contraction T₁:T₂−c tr T₁ tr T₂ gives, after extracting 1/4 and spatial form factors,

    (1−c)(kₓ²−kᵧ²)² − 2ω²(kₓ²+kᵧ²) + 2ω⁴.

For a massless pole c=1/2, for a linear massive spin two c=1/3. The Fourier convention is exp(−iωt). The trace enters because a spatially traceless displacement still has a density. The conjugate-source sign is fixed by positive static Newton exchange. The propagator in position space is exp(−λr)/r with λ=√(m²−(ω+i0)²), times 2G in the quadratic cross action. Acting on a radial function f on axis, (∂xx−∂yy)² gives 4(f″−f′/r)/r², and the transverse Laplacian gives 2f′/r. The same kernel applies to cross and there is no plus-cross mixing by axial symmetry. Thus for z=λr and x=ωr, per unit G,

    Bₘ(r) = exp(−z) [2(1−c)(z²+3z+3) − 2x²(1+z) + x⁴]/r⁵
    K(r) = B₀ + j t B√s/(t−s) + |j| s B√t/(t−s).

Here j=1,−1,0 means same leaf, opposite leaf, massless alone. The squared masses s=13.1779289617, t=13.4100382829 are fixed decimals. At zero frequency B₀=3/r⁵, also from the Newtonian quadrupole expansion. [SymPy](instrument.py) checks the conserved stress, contraction and fourth derivatives. An independent integral of the radiation angular pattern gives Im K = ω⁵∫₀¹(1+6u²+u⁴)cos(ωru)du/8 below both gaps. It agrees numerically and supplies the positive vacuum radiation damping 2Gω⁵/5 at zero separation. Conservative self terms are absorbed in calibrated inertias and frequencies.

## A single-sided measurement

Use X for the local quadrupoles, y for the one remotely active plus quadrupole and kᵢ=G K(Rᵢ). With local inverse response D (including mutual interactions), remote inverse response B, and applied generalized forces F,

    D X − k y = F,       B y − kᵀ X = 0.
    D₊ = D − k kᵀ/B,     D× = D,      E = D× − D₊.

This Schur complement retains repeated scattering when inverted. Reciprocity uses a transpose, not a Hermitian conjugate. B includes self-reaction without the explicitly retained local degrees. At a singular frequency no inverse is assumed. Three independent local drives per polarization determine the response matrix, then invert it. Equivalently clamp the desired motions and measure the required forces. A passive single damped target with displacement x, Q=M a x, has B=(Ω²−ω²−iγω)/(Ma²) before radiation. More internal modes can share the same spatial vector. No phase synchronization, oscillator matching, gain, clock or recorded answer at B is used.

[Lean](Echo.lean) checks elimination, the rank-one minor E₁₁ E₂₂=E₁₂², the quotient Eᵢ₁/E₁₁=kᵢ/k₁, a coherent null and the determinant from an additional direction. Demand a nonzero denominator. A local motion proportional to (k₂,−k₁,0) excites no target, a prediction for a further drive after the calibration. At ω=2.5 the direct block solution agrees and the null residual is below 2×10⁻¹⁵ in the normalized calculation. Reversing all target quadrupoles is invisible. An isotropic target with equal susceptibility in both channels cancels completely. A nonzero difference of two collinear polarizabilities also gives rank one, but the cross reference then includes a target contribution.

## A less demanding variant discovered after scoring

[Supplement](gain.md) · [Computed ratios](tests.log) · [Range proof](range.md)

Drive station 2 alone while clamping 1 and 3. Read two orthogonal components separately, with the same measured local drive amplitude or normalized by its monitor. For i=1,3 take Wᵢ = (D₊)ᵢ₂/(D×)ᵢ₂ − 1. A multiplicative complex row or drive gain common to both channels divides out, including a fixed cable delay. If the only off-diagonal baseline is mutual gravity, Cᵢ=−(D×)ᵢ₂ is the direct local transfer at the corresponding spacing. Then

    W₃/W₁ = (k₃/k₁)(C₁/C₃).

The unknown target, center coupling, overall sign and the independent absolute detector gains drop out. Equal nonzero references give just one complex ratio. Two paths of equal strength suffice even if their common strength is unknown. Each receiver needs a stable local coherent reference to compare its own two runs. A joint timestamp between receivers is unnecessary when each uses a repeatable phase marker from the same local drive. Transmitting that marker belongs to A. Use equalized paths or monitor phase changes. Uncontrolled drift, clamp leakage or polarization mismatch spoils the inference. No sensitivity advantage follows from taking a ratio of differences.

## Surviving alternatives

At one frequency an anisotropic local inverse matrix D−E with no B gives exactly the same local response. In [the numerical examples](instrument.log) both such matrices are dissipative with minimum damping eigenvalue above .52. This is a pointwise passive mimic. It needs a freely chosen local matrix, and does not prove a causal broadband realization with gravity as the only mediator. A 1% single-entry contamination already biases the first complex ratio by .00217 or .00488. The [independent rival](rival/README.md) passes a pilot and every single-channel test with extra directions. A positive real Laplace comparison constrains them under fixed coupling directions. A local spring and damper bridge can evade that assumption.

Below both thresholds set Yᵢ=Im Kᵢ from the angular integral. For ρᵢ=Kᵢ/K₁, the inferred real part of K₁ is (Yᵢ−Re ρᵢ Y₁)/Im ρᵢ. Comparing stations 2 and 3 removes any unknown real conservative response at those points. At .25 the same-site inverse amplifies numerator errors by about 303000. At 2.5, the radiation-only consistency equation has at least six numerical candidate ranges for each placement in the prior interval. The [successful bound](range.md) needs the conservative kernel too. A remote clock can be avoided in this linear inverse problem. Arbitrary local backgrounds cannot.
