# From nonrelativistic stability to a short-distance bound on charge

[Original static result](../LAW-0209/spectrum.md) · [Action](action.md) · [Formal limit](Ultraviolet.lean) · [Spectral moments](model.log) · [Ground energy](gravity/README.md)

## A stronger obstruction for point charges

**Analytical result with proved limits.** Use the rest-subtracted spinless kinetic energy 2√(p²+m²)−2m and instantaneous attraction 4παD(Q), Q the transfer squared, in three spatial dimensions. Subtract isolated self energies. Suppose X(Q)=∫t/(Q+t) dw with a probability measure on positive finite t. Allow infinitely many thresholds. For the direct point source D=1/(QX), take a normalized wave in position space (K²/π)^(3/4) exp(−K²r²/2). Its density transform is exp(−Q/(4K²)). The kinetic expectation is at most 2√(3/2)K. The attractive expectation is

    (2α/π) ∫₀^∞ exp(−p²/(4K²)) dp/X(p²)
      ≥ (2α/πe) K/X(K²).

Restrict the integral to [K,2K] and use monotonicity. Any positive probability mass above a fixed positive threshold bounds 1/X by a linear function of Q, so these expectations exist. At K=√n the energy tends to minus infinity. [Lean](Ultraviolet.lean) proves dominated convergence X(n)→0 for arbitrary such measurable spectra and collapse given the scaled energy inequality. The Fourier and Gaussian estimates connecting these statements are analytical.

This eliminates **both infinite-tail escapes** of LAW-0209 for this relativistic kinetic energy, even without shear, growth or magnetic restrictions. Their previous nonrelativistic bounds stand. In either tail the nth shell contributes order (4ⁿ)^.54 to M₀, which diverges. For truncated normalized measures τ→∞, so the projected F→1 at fixed Q. The normalized source weights t dw/τ place vanishing weight on each fixed compact set. There is no finite first moment defining the proposed projection in the limit. The old paired responses .11342608 and .11342376 M_P survive as finite moments. The former intensity diverges and the latter causal conversion is .134644 M_P.

### Why the critical strength is sharp

For D_P the attraction in position space is α∫exp(−√t r)dμ(t)/r, μ=δ₀+ν with total W. It is bounded above by αW/r. The sharp form inequality 1/r ≤ (π/2)|p| gives stability for παW/4≤1. Here is the normalization check, also compare the [spinless relativistic Coulomb literature](https://arxiv.org/abs/hep-th/0101223). In momentum space use measure d³p/(2π)³, kernel 4π/|p−q|² and positive Schur weight 1/q². The row integral is π/(2p), from angular integration and

    ∫₀^∞ log((1+x)/|1−x|) dx/x = 4 Σ_{j≥0} (2j+1)⁻² = π²/2.

Apply the symmetric weighted square inequality and divide by the weight. To see sharpness take the weight itself on 1≤p≤R. Its |p| form grows as log R. The normalized ratio averages the same positive integrand with factor (1−|log x|/log R)₊ and tends to π/2 after the angular prefactor 1/π. If παW/4>1 choose finite R giving a strict violation, then dilate its normalized wave to momentum K. After division by K the kinetic energy tends to 2|p| in expectation and the attraction to αW/r by dominated convergence. This proves collapse on the supercritical side. Equality ensures a lower bound, without settling the atomic gate.

For a positive bare fraction η in the **direct** model, D=1/[Q(η+z(Q)/Z)] with z(0)/Z=1−η. Positive kinetic energy and diagonalization give W=1/η. Hence η≥πα/4=.00573132727 is required and sufficient for boundedness in this model. For P at zero bare A coefficient,

    π α W / 4 = π² M₁ / M₀²,      1/W = .00573161112  (main example).

The cancellation of explicit α uses the optical normalization Z=4π/α. The fitted spectrum still depends on that input. The critical inequality constrains its shape, without predicting α. This instantaneous analysis omits spin, negative-frequency matter, transverse radiation, pair creation, vertex corrections, mass renormalization and moving-state recoil. It does not establish a vacuum instability of a local relativistic field theory.

## Can a stable system still bind too deeply?

**Certified comparisons after analytical Fourier reduction.** Use electron units. The 1s Schrödinger trial with κ=α/2 gives binding at least B₀=κ² because 2√(1+p²)−2≤p² and ν≥0. For an upper bound set s=√(1+p²)−1, a=1.005κ, z=p²+a², h>0 and φ=1/z²+h/(p²+1). For the positive attraction V the Schur inequality gives ⟨V⟩≤∫|ψ|²(Vφ)/φ in momentum measure. A Yukawa mass u gives the row

    α/[2a(p²+(a+u)²)] + hα atan(p/(1+u))/p.

This follows by Fourier inversion of exp(−ar)/(4πr) and differentiation in a. The [second derivation](gravity/README.md) gives the details. M₀=39.4980934 and M₁=158.063288 in tower units. In electron units L=∫dν/u²≤m_e²∑∫φ_row J/t² dt/Z<.00016 from the low-Q expansion before subtracting C. Thus ∫dν/u<.19 by Cauchy. At H=10⁹, H²D_P(H²)−1≤1/X(H²)−1<1, so at most two extra units have u≤H. W<175. With A=α/(2a), bound Vφ by

* s≤1, use A(1/z+.00016)+hα(1+.19).
* 1≤s≤2×10⁶, use A(3/z+175/H²)+hα(3π/(2s)+175/H).
* s≥2×10⁶, use 175A/z+2h(.999951)/s.

The [forecast](schur-plan.md) h=3/2 **fails** the sufficient bounds at s=1/20 and 1. After seeing this, h=8 passes. [Exact polynomial checks](schur.py) subtract each envelope from (2s+1.01κ²)φ. For [l,r] use s=(l+rx)/(1+x), x≥0, splitting the low interval at .01. For the last use s=l+x. All numerator and denominator coefficients are nonnegative with positive constants. The separate [reviewer's certificate](gravity/Schur.lean) uses 1/(p²+κ²)²+2/(p²+κ²), a different spectral split and [Z3](gravity/bands.log). Both reach the 1% goal. Its [post-score refinement](gravity/refine.log) gives 1≤B_atom/B₀≤1.0002. The .0001 sufficient envelope fails at p=1/128. The precise energy remains unknown.

## Is proximity to collapse robust?

[Full enumeration](discrete.log) · [Continuous filter changes](filter.log) · [Forecast after seeing the proximity](discrete-plan.md)

Hold the old cuts at their charged-row formulas, refitting stress multiplier g and common new mass M. Let (i,j,l) be neutralizations at thresholds 2,8,32 with maxima 64,84,2. Preserve the unfiltered magnetic coefficient 75 by i+j+l=32+6k. This condition concerns the unfiltered logarithm only. It does not enforce vacuum energy cancellation. Enumerate count triples, without distinguishing permutations within identical multiplets.

| k | Triples | Subcritical | Minimum to maximum παW/4 |
|---|---:|---:|---:|
| 5 | 186 | 3 | .99989137 to 1.02419590 |
| 6 | 195 | 0 | 1.00223246 to 1.02484429 |

The three are (0,62,0), (0,61,1), (0,60,2) at 53.93618–53.93721 GeV. Continuous squared-charge transfer from 8 to 2 crosses within [.12921352,.12921353] of one neutralization with l=0. Changing the 4-row filter height from 1 to .999, applied to both stress and current with a refit, moves the main ratio from .99995048 to 1.00040094. The independent change to the 16-row moves it down to .99982293. The uncompensated k=5 control is already supercritical at 1.00022838. These are conditional outcomes in the prescribed family.

**Why the mass brackets work.** At fixed M stress decreases with g. At fixed g the added row has shear proportional to [x/(4M²+x)]^(3/2) on 0≤x≤12/g and decreases with M. This encloses g between endpoint solutions. Bracket the optical constraint with opposite Arb signs. For uniqueness along the stress surface, the endpoint marginal optical return per stress is g or smaller in every row (neutralizing decreases it). Thus z_g/T_g≤g for total cost T. Since T_M<0, dz/dM along the surface is at most z_M−gT_M<0, by the strictly decreasing added surplus density in [LAW-0208](../LAW-0208/budget.md). The exponential estimate is only a bracket proposal. With the main compensation, bare direct η from zero to .01 raises M from 53.93618 to 127.59026 GeV. Stability starts at **88.34784 GeV**, above 80 and below 100. The latter requires η=.00717018. This lower mass condition applies to that refitted common-mass family only.

## Which scale is tested?

The [scores](model.log) use Λ_F=C^(−1/2) from the derivative at zero, 1/√(6C) from the three-dimensional rms convention and F=1/2 at positive momentum. The product QX increases strictly to τ. The half point therefore exists uniquely. Gravity uses X_g(Q)=1−Q∫φT/(t+Q)dt/B, including photon stress. The paired crossing solves X_g(4Q)−4X_g(Q)+3=.05 with the previous slope subtraction. It differs from the old relative 1% gate, which remains at about .0470 M_P. The conjectural causal scale uses .0652038379215(∫tφT dt)^¼ with the conversion fixed. Its coefficient is a supplied decimal. For the paired p and causal c, 101p<99c [certified](model.py). The intersection of the 1% bands is empty [proved implication](Connection.lean). A separate rate inferred from a different filter or a new causal conversion changes the question.

## Upgrading the earlier static proof

[Stability.lean](Stability.lean) handles real integrals. On a dyadic shell [A,2A], set a=√A, d=δ A^(1/2−r), Y=√d. In thin use y=√(t−threshold), β²≤y²/A on support, zero extension outside, and f including the shell indicator. In thick use β²t≥d. Summing gives

    b_n ≤ (4/3)N(2A) δ^(3/2) A^(−1/4−3r/2) + 24H_n/δ,

where b_n is the shell current divided by √A and H_n its integrated tʳ-weighted shear. The change of variables, summation, logarithmic endpoint and convolution in [LAW-0209](../LAW-0209/spectrum.md) remain analytical. For the radial estimate Hardy follows by integrating (xu²)′. The Hamiltonian bound integrates the square x²(u′+au)² with the short attraction integrand bounded above by cu²/4, 0≤c≤1. Lean assumes a differentiable real wave, continuous derivative and zero outer value. Angular decomposition, extension by density and construction of the short-potential envelope remain analytical. This proof concerns the prior Schrödinger model. The relativistic bound above uses a different inequality.
