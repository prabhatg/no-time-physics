# Can a charged chiral boundary hide its mirror?

**Proved algebra, certified finite tests, conditional gauge bound.** A free 4+1 dimensional Wilson slab has one light 3+1 dimensional surface sector on each face with opposite Weyl orientation. At 16 layers its mixing mass is below .000030 in the chosen units. The uniform photon still sees both. Even allowing a prepared superposition of bare photon modes, at least **1581 layers** are necessary for the specified simultaneous charge-selectivity and RMS mass tests. The first standing mode is then already light. This is an independent check of the chirality challenge in [Agent B #437](https://github.com/prabhatg/no-time-physics/pull/437) using a variant of [Shamir's boundary mechanism](https://arxiv.org/abs/hep-lat/9303005).

[Plan](plan.md) · [Gauge](gauge.md) · [Generator extension](commutant.md) · [Resolution](resolution.md) · [Bulk check](winding.md) · [Lean](Slab.lean) · [Exact and SMT](guards.py) · [Replay](replay.sh)

## Surface spectrum

Supply continuous Hamiltonian time, pitch a=π/8, N normal layers j=0…N−1 with open ends, and three periodic spatial directions. At angle tᵢ=apᵢ use

    b=b₀+Σ(1−cos tᵢ),   b₀=1/2,   K=Σ σᵢ sin tᵢ,
    (Dv)ⱼ=b vⱼ−vⱼ₊₁,   v_N=0,
    aH = [[ K, D† ], [ D, −K ]].

K acts on the spin index, D on layers. Introduce compact links on hops when defining the common current. Spectrum tests use the trivial background. Squaring H cancels the mixed terms. The two squared blocks have the same spin-independent spectrum with normal terms D†D and DD† related by layer reflection. The determinant of D is bᴺ. At finite N the light modes are a mixed Dirac pair. The two spatial kinetic symbols carry opposite signs. [Lean](Slab.lean) checks the cancellation of signed counts and [the exact verifier](guards.log) checks matrix products and all eight corners. At the origin b=.5 while all other tangential corners have b≥2.5 and singular values at least b−1. Thus no other corner supplies a light species.

For 0<b<1 the trial vector proportional to (1,b,…,bᴺ⁻¹) has residual norm ≤bᴺ. All singular values except the lowest are at least 1−b by interlacing the trailing principal block of D†D, whose diagonal is 1+b² and off-diagonal −b. In a half-space D has the geometric zero mode and D† has no normalizable one. The opposite orientation lives on the far face of the finite slab. This open normal boundary changes the assumptions of the [periodic chirality test](../../LAW-0200/balance/README.md), while every finite vectorlike slab retains zero net chirality.

[Arb](spectrum.py) brackets the first eigenvalue of D†D using sign changes of successive shifted leading minors, equivalent to counting negative LDL pivots. Adjacent bracketing points have zero and one negative eigenvalues. The normalized eigenvector follows the tridiagonal recurrence. An initial attempt to certify the gap using b²ᴺ<(1−b)² failed at N=4,P=2. The inertia test covers that row. For λ the lowest eigenvalue, E=√(Σ sin² tᵢ+λ)/a. At P=0 the mass test E≤.0025 first passes among the tested widths at N=16. At N=16 the first and last probabilities for the D†D vector are about .750000004 and 3.93×10⁻¹⁰. DD† exchanges them. At all widths, the phase speed √(E(P)²−E(0)²)/P passes 1% at P=.25 and misses at P=1,2. At N=48 the latter speeds are .97450 and .90032. [Rows](spectrum.csv) give N, four times P, λ in 10⁻⁶⁰ ticks and E, left and right probabilities, speed in 10⁻¹⁷ ticks rounded down, then gate. Zero ticks can represent tiny positive probabilities.

**Periodic control.** Closing the extra direction gives a normalized four-sine and Wilson mass map to the unit four-sphere, mass b₀−1+Σ₁⁴(1−cos tᵢ). At b₀=.5 set uᵢ=1−cos tᵢ. The squared lattice gap is 1/4+Σuᵢ+2Σᵢ<ⱼuᵢuⱼ. For the negative mass pole every preimage is a corner, with sign (−1) to the power of its π-coordinate count in the convention of positive origin. [Certified](bulk.py) signed counts are 0 at b₀=1.5 and 1 at .5. This is the bulk degree by the regular-value formula, not a net excess of charged Weyl particles in the finite slab.

## Which electric charge survives?

A conserved momentum-independent internal generator must commute with H(t) for all t. Odd momentum differences give the three matrices τ₃⊗σᵢ and changing one cosine at a corner gives τ₁⊗I. [Exact rank 16](guards.py) shows their products span all spin and orientation matrices. The generator therefore acts on layers only. Commuting with the remaining hops forces commutation with the one-sided shift and its adjoint. Applied to the kernel of the shift and its successive adjoint translates this gives the same constant on every layer. [Lean](Slab.lean) proves that the equivalent entry recurrence forces a scalar over any type with zero and Z3 checks the diagonal connectivity on the tested slabs. These results use the bare generator of a single species, prior to any gauge breaking. Cutting the normal hop removes one constraint. A surface-only electric interaction violates the bare Ward requirement unless the missing normal transport or additional dynamics is included.

For an independent physical control, supply a free nearest-neighbor Maxwell field in the normal direction with equal kinetic coefficients. For real layer profile q define

    m² = qᵀLq / (a² qᵀq),   qᵀLq = Σ(qⱼ₊₁−qⱼ)²,
    g₁ = lᵀq,    g₂ = rᵀq.

Here l and r are the two reflected probability profiles at rest. A zero mass mode is uniform. Every individual standing mode has definite reflection parity since this path spectrum is simple. Thus |g₁|=|g₂|. Sending the mirror to infinite distance makes a nonzero uniform photon nonnormalizable with this norm.

Even allowing arbitrary superpositions, require g₁=1 and |g₂|≤.01. This normalizes the relative coupling, allowing arbitrary overall gain. The profile range d is at least .99 and every value has magnitude ≤1+d. Cauchy gives m≥99/[199 a√(N(N−1))], already above .026 at N=48. [Rows](guards.log) give this floor and the first standing mass rounded down in 10⁻⁸ ticks.

**Sharper certified threshold.** The first width permitting an RMS mass ≤.0025 with this ratio is N=1581. This is a superposition condition, not a light chiral photon eigenstate. Set λ=(a/400)², θ=2 asin(a/800), A=L−λI. For 2≤N≤1581, 0<Nθ<π and A has one negative eigenvalue, the constant direction. For i≤j the symmetric inverse has entries

    Gᵢⱼ=−cos((i+1/2)θ)cos((N−j−1/2)θ) / [sin θ sin(Nθ)].

Apply the cosine addition formula to obtain the three-term inverse recurrence with reflected endpoints. [Arb controls](bulk.log) check three columns at seven sizes. For F=r−αl with |α|≤.01, q must be orthogonal to F. If S=FᵀGF<0 then A is positive on that hyperplane. Indeed GF already carries the sole negative direction and is A-orthogonal to the hyperplane. Reflection symmetry splits S/(1−α)² into a constant even contribution and a nonnegative odd contribution times ((1+α)/(1−α))². Thus α=.01 is the most permissive.

At α=.01 the maximum over reflected probability profiles is bounded by a face point source. On unit-sum probabilities l, S is convex because variations of F have zero sum and G is positive on that subspace. At any vertex i the diagonal Gᵢᵢ≤G₀₀ by the cosine product identity, and the cross entry Gᵢ,ₙ₋₁₋ᵢ≥G₀,ₙ₋₁. [Arb](profile.py) certifies this upper bound negative for every N=2…1580. N=1 has no contrast. At 1581 the actual profile gives S≈.27123 and lᵀGF≈−1018.57. A witness is

    q = 1 − (1−α)GF/S

with 1 the constant vector. It has Fᵀq=0, lᵀq>0 and qᵀAq=−Nλ−(1−α)²/S<0. Rescale by lᵀq. The first standing mass has fallen to about .00506. Preparing this profile requires coherent excitation across a large extra dimension. Its shape will change under free evolution.

For the 1581-layer computation it suffices to take lⱼ≈3·4⁻ʲ/4 through j=127. By the trial residual and singular gap above, the orthogonal component of the normalized trial vector has norm ≤2·2⁻ᴺ. The l¹ distance between squared components is at most twice this by Cauchy applied to the sum and difference of normalized vectors, after phase alignment with a harmless factor two of slack. Normalization and truncation give total error ≤16·2⁻ᴺ+4⁻¹²⁸. The code inflates both bilinear forms using |Gᵢⱼ|≤1/[sin θ sin(Nθ)]. [Profile results](profile.log) are in 10⁻¹⁰ ticks.

## What a chiral completion would still require

**Certified finite count.** Use left-handed species ordered Q,uᶜ,dᶜ,L,eᶜ,νᶜ with integer hypercharges (1,−4,2,−3,6,0), dimensions (6,3,3,2,1,1). The triplet cubic anomaly, mixed color and weak sums, linear and cubic hypercharge sums vanish. Four weak doublets give even parity. Reversing the signs and representations for the mirror keeps all zeros. Multiplications by 1…4 pass equally. This checks anomaly arithmetic only. There is no opposite nonzero hypercharge within one mirror family, so mirror-only charged Weyl bilinears cannot give bare invariant masses. Pairing with the corresponding light fields would remove the desired chirality too. The neutral singlet is an exception.

A positive completion needs a gauge-consistent chiral measure, charge conservation including possible inflow, an actual selective mirror gap and a surviving light spectrum. Exact N=2 hypermultiplets retain conjugate matter. One cannot remove the mirror by deleting half the current and keep the prior determinant as a proof. An interacting mirror sector, a projected boundary construction or new gauge dynamics would require fresh checks of the vacuum, charge and gravity. No explanation of three families or a Spin(10) embedding follows.

The bulk degree and extra corners depend on the cutoff. The small splitting comes from the boundary separation and the finite-wave failures depend on pitch. Time and length are supplied. A fundamental metric remains possible. Run bash replay.sh to check the Lean identities, exact matrices, Z3 tests and intervals. Spectral and variational reductions remain analytic assumptions of the certificates.
