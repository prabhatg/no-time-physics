# A charged gap with all scalar loops and no static spectator

**Analytic exclusion, certified constants.** A fixed positive soft strength and a fixed number of free-in-a-given-field complex scalars on the isotropic Maxwell lattice give a strictly positive lower bound on the charged gap in lattice units, uniform in spatial volume. This extends the [previous quenched walk bound](../../LAW-0201/band.md). In a grounded box the charged operator can be dressed with the electric flux ending on the boundary. There is **no return line in time**. Its energy is relative to the vacuum. The lower bound also applies to the lightest state in this charge sector under the transfer argument below.

The assumptions matter. The bare scalar mass squared is nonnegative, each hop is the nearest-neighbor one, and no stabilizing quartic or negative mass counterterm is present. The field and time step are supplied. This conclusion cannot exclude a charged continuum theory with its mass tuned differently or decide whether subtracting a sector-dependent energy yields useful **differences**. Nor does it establish a Lorentzian spectrum for a general nonlocal covariance.

**Independent screening result.** In the same loop expansion a static Wilson rectangle can always be screened at perimeter cost. Thus the quenched high-frequency suppression of *every* prescribed loop does fail after feedback. A scalar charge that screens a contour can itself be costly.

[Forecast](plan.md) · [Boundary extension](extension.md) · [Constants](constants.md) · [Detector](ring.md) · [Lean](Feedback.lean) · [SMT](guards.py) · [Geometry](geometry.py) · [Arb](scales.py) · [Exact ring](ring.py) · [Replay](replay.sh)

## Fields, probes and normalization

This independent physical audit used the LAW-0201 hopping action and the question of closed-loop backreaction. The parent asked for a reverse-loop test after the absolute bound was formulated. The stopping-time construction and the neutral expansion use the [previous transfer study](../../LAW-0201/transfer/README.md). The field averaging, transfer sector and perimeter calculation here are additional arguments.

On a four-dimensional Euclidean lattice with common pitch a write A for dimensionless link angles, d for forward differences **without** division by a and q for bare e². The Maxwell weight is exp(−‖dA‖²/(2q)), q>0. Use N complex scalar species of unit charge. A mode of species j has dimensionless action

    φ† Kⱼ φ = Σ_links |e^(−iA) φ_next − φ|² + a² mⱼ² Σ_sites |φ|².

This is ordinary scalar electrodynamics with no scalar self-interaction beyond the electromagnetic coupling. N counts complex fields, not balanced multiplets. On a finite spatial cube impose zero exterior scalar and include crossing links, so the diagonal is bⱼ=8+a²mⱼ². Set links whose endpoints are both exterior to zero. Include all plaquettes touching the remaining links. Ground gauge transformations on exterior sites. First use a finite time interval and scalar Dirichlet end terms, then take its length to infinity. This gives a strictly positive scalar matrix even for mⱼ=0. Integrating the matter gives the **full** weight ∏ det(Kⱼ)⁻¹. The propagator of a species in this sea, conditioned on A, is Kⱼ⁻¹. A pair of distinguishable species with opposite line orientations has the product of their two conditional propagators. There is no valence approximation for these observables. N=0 is only a quenched control.

Under φ→exp(iγ)φ, A→A+dγ each hop telescopes. The first and second variations of a walk phase along a test link are proportional to iJ and −J² for net oriented traversal J (orientation chosen accordingly). Open endpoints are canceled by a dressing. Closed currents have zero divergence. The contact and cross terms add to the net square. [Lean](Feedback.lean) checks this identity. [Exact cycle algebra](geometry.log) verifies the one- and two-insertion gradient Ward cancellations and rejects deletion of the contact. Every Wilson response is averaged with the same determinant as the matter. The scalar sea is essential in what follows.

## How much the sea can concentrate a turn

Consider an interior elementary plaquette and a real field displacement h equal to its oriented boundary current divided by two. Its norm is one, its divergence is zero, and ‖dh‖²≤9. In the infinite lattice its own curl is 2 and 20 neighbors have magnitude 1/2. Condition on the other coordinates in a spacetime transverse gauge and call the h coordinate x. Let f(x) be the conditional density.

Write G=K⁻¹ for a single species. Absolute walk weights give |Gᵢⱼ|≤G_free(i−j) for the massless infinite-volume dimensionless inverse. In particular at adjacent sites the bound is g=G_free(0)−1/8 by the free equation. For the sea action,

    (log det K)″ = Tr(G K″) − Tr[(G^(1/2) K′ G^(1/2))²] ≤ 2g Σ h_e² = 2g.

The last trace is nonnegative by Hermiticity. This is an upper curvature bound. No log-concavity of the full weight is required.

**Certified g<1/32.** For p uniform in the momentum cube let P=Σ cos(pᵢ)/4. The return sum is g=Σ_{j≥1} E[P^(2j)]/8. On P≥0, 1−P≥|p|²/(2π²). Bipartite symmetry and the Gaussian integral over all real momenta give E[P^(2j)]≤π²/(8j²). Up to j=128 count walks by splitting the steps into two planes, each with binomial(2k,k)² returns at length 2k. Bound the remaining contribution by 10/(64·128). The resulting [rational bracket](scales.log) is inside [.029736650804,.030957353930].

Consequently the one-dimensional Fisher information obeys

    E_f[(log f)′²] = E_f[−(log f)″] ≤ I = 9/q + N/16.

Boundary terms vanish by the Gaussian tail and smooth bounded determinant factor in finite volume. For bare covariance dominating q times the inverse Maxwell operator on transverse space, the same inverse bound holds by matrix ordering. For compact Wilson action βΣ(1−cos dA) use I=9β+N/16 instead. One may average over a whole period 4π of the h orbit at fixed initial configuration, using Haar invariance and weighting the orbit with the full action. This also works at β=0. The compact extension concerns the walk bound without a claim of a detected photon.

A plaquette phase changes by 2x. With r=|E_f exp(2ix)|, integration by parts against the centered exponential and Cauchy–Schwarz give 4r²≤I(1−r²). Thus for plaquette flux F,

    E_f cos²(F/2) ≤ c² = [1+√(I/(I+4))]/2 < 1.
    θ = 1/4 + 3c/4.

On plaquettes with disjoint edge sets no other chosen flux depends on x. Iterating conditional expectation bounds the product of the squared cosines by c^(2k) for k turns. This step does not assume independent plaquettes. It avoids assigning Gaussian Wilson factors to the full interacting field.

## Switching, including general endpoint dressings

Pair the two routes around each two-step orthogonal turn of the open walk at fixed gauge field. Their mean phase has magnitude |cos(F/2)|. Given the endpoints of each pair of steps, both routes have equal bare weight. If only one survives at the boundary, the mean has magnitude at most 1/2≤c, and if neither survives the term vanishes. For an endpoint dressing D(A) independent of the chosen walk, Cauchy–Schwarz gives at most ‖D‖₂ cᵏ after field averaging over a pattern of k turns. All unpaired phases have unit modulus. Another fixed path is allowed in this estimate.

For displacement n choose the oriented axis along which it reaches R=‖n‖∞. Inspect the two steps following the first even time the walk reaches at least 4j, j from 0 to floor(R/4)−1. These start at coordinate 4j or 4j+1. Each inspected plaquette lies between 4j−1 and 4j+2 in that coordinate. Swapping the two routes preserves the entire even skeleton. [Enumeration](geometry.py) checks all 24 orientations and disjointness, and [Lean](Feedback.lean) checks the finite recurrence used in the earlier audit. The angular average pays c for 48 of 64 ordered step pairs, 1 for the other 16. At each first hit, drop the killing factors on the prefix and sum over first-hit probabilities of total at most one. The suffix after the last inspected pair sums to at most G_free(0)<1. These estimates also apply to diagonally truncated boxes by putting zero weight on forbidden paths, without conditioning the walk to stay inside. A freely summed second line has the same upper bound of one. Hence

    |⟨D(A) K⁻¹(n,0)⟩| ≤ ‖D‖₂ θ^floor(R/4).

The pair obeys this as well. In these expressions the necessary gauge phases are included in D or the second line. The inequality extends to bounded-norm endpoint dressings and even to subexponential growth in R for the asymptotic decay rate. To evade it at fixed n₀-directed displacement in lattice units by operator normalization alone requires an exponentially growing second-moment budget when aE is below the floor. A path-dependent return that retraces every hop sets the Wilson phase to one exactly. This recovers the free walk by changing the observable and violates the common-dressing assumption.

## Positive transfer with charge ending at the boundary

**Analytic argument for the local Maxwell law.** The supplied spatial frame is a finite connected cube. On each slice let d_s map interior site potentials extended by zero outside to the retained spatial links. Resolve

    A_s = B + d_s σ,   d_s† B=0,   σ=(d_s†d_s)⁻¹ d_s† A_s.
    Φ = exp(−iσ)φ,     α=A₀+σ_time−σ_next.

Φ is a gauge-invariant charged variable with a Coulomb dressing to the grounded boundary. Its two-point phase has norm one and depends only on the endpoint slices. It has no static spectator. Electric energy separates into ‖B′−B‖² and ‖d_s α‖². The magnetic quadratic form on B is strictly positive. Indeed a curl-free field extended by zero to the full simply connected spatial grid is a gradient, with its potential constant on the connected exterior. Subtract the constant, then transversality forces that potential to vanish. [Exact checks](geometry.log) compute ranks and projection identities on cubes of side 1,2,3.

After removing the gauge volume the symmetric transfer is T=V T₀ V with V the exponential of minus half the scalar spatial and mass action and half the magnetic action. Up to configuration-independent factors the one-step kernel T₀ is

    exp(−‖B′−B‖²/(2q)) ∫ dα exp[−‖d_s α‖²/(2q) − Σ |e^(−iα) Φ′−Φ|²].

The scalar sum includes all species at every site. The Cartesian Gaussian convolution is a positive operator and commutes with independent site phase rotations. Averaging the rotation with this Gaussian multiplies each angular mode by exp[−q nᵀ(d_s†d_s)⁻¹ n/2]>0 with n the summed local charges. Thus T is positive self-adjoint. V is square integrable from the magnetic bound and the spatial Dirichlet scalar gap (take absolute amplitudes before comparing to the free Dirichlet form). The bounded T₀ kernel makes T Hilbert–Schmidt. Its real position kernel is strictly positive, giving a simple positive vacuum. Dirichlet time caps have nonzero vacuum overlap. These facts justify the ground-state limit and spectral reading for Φ.

**Why a hidden lower charge eigenstate cannot evade this operator in the box.** Fourier transform the transverse real B coordinates and each complex scalar angle, retaining the positive radii. Each flavor's total angular momentum is conserved. T₀ has positive radial kernels in every angular mode, by the positive Fourier coefficients of exp(2rr′ cos θ) for r,r′>0. It is diagonal with strictly positive multiplier in transverse momentum and local angular numbers apart from this radial kernel. In V the angular Fourier expansion on each interior bond has positive coefficients from exp(rr′ cos θ) with the phase shifted by B on that bond. A chosen integer bond flow changes local angular numbers by its divergence, and shifts transverse momentum by its transverse projection. The magnetic Gaussian has **strictly positive** Fourier density on the full transverse space. Thus that shift still permits every final transverse momentum. Every change at fixed total for each flavor is realized by an integer flow along a spanning tree (or by successive transfers along a connected traversal). [Lean](Feedback.lean) verifies the partial-sum flow identity and zero terminal current. The expansions converge absolutely for fixed radii.

Consequently T has a strictly positive kernel in this representation within each total-charge sector almost everywhere. The simple principal eigenfunction of each sector can be taken strictly positive there, by the compact positive-kernel variational argument using absolute values. The unique vacuum lies in the all-zero sector by global phase invariance. Multiplication by Φⱼ(x) shifts one local angular number by one and multiplies by the positive radius. Its image of the vacuum has strictly positive overlap with the principal eigenfunction in that one-charge sector. This last step uses scalar hopping positivity and the grounded geometry. Arbitrary sign weights, periodic Gauss projection and unspecified nonlocal gauge actions do not inherit it.

Thus in each grounded box the lowest charge-one energy above the vacuum obeys

    aE ≥ −log(θ)/4 ≥ 3/[32(I+4)].

This follows by taking the long-time slope of the positive two-point expansion. There is no required uniform lower bound on the finite-volume overlap because the energy estimate is taken before increasing the box. The same lower bound holds for limits of those gaps. An unrelated infinite-volume sector needs a separate construction. At q≥1/8, even letting N run, the weak bound requires N+1216≥3/(2aE). A negative bare mass stabilized by new interactions, extra bulk fields or a new transfer law would require a new curvature and path argument.

## Soft strength, finite numbers and controls

The q in the proof is bare. In the Maxwell case a lower bound on the full transverse susceptibility also suffices. In finite volume expand each det K⁻¹ by exp(Σ Tr(H/b)ˡ/l), where H is hopping and b the positive diagonal. The spectral radius of |H|/b is <1 by Dirichlet killing. This gives positive Poisson activities of closed walks of all lengths. Pair a fixed transverse real source tJ and its negative in the Gaussian integral. If D₀ is the bare covariance and L the total sea loop current,

    ⟨exp(it J·A)⟩ = exp(−t² J·D₀J/2) E_* cosh(t J·D₀L).

The probability * weights the Poisson sea by exp(−L·D₀L/2) and normalizes it. The characteristic function is at least its bare value. Expansion at zero gives Var(J·A)≤J·D₀J. Hence a measured soft two-point strength ≥1/8 normalized to the Maxwell test also requires q≥1/8. This does not guarantee that strength or equate it to arbitrary nonlinear work readings. It gives nonnegative path averages for conserved integer currents in the sea, needed for the neutral moment argument.

**Certified bounds at q=1/8.** [Scales](scales.log) report lower and upper ticks of 10⁻¹² for the floors, with the first dyadic exponent k such that a=2⁻ᵏ excludes E=1. The initial grid began at 11 and already failed the visibility condition. We extended it down to zero to locate the crossing. The coarse control uses 16/q+2Nπ²/16. Compact rows use β=0 or 8.

| N complex fields | lower aE | first k | coarse first k |
|---:|---:|---:|---:|
|0 (quenched walk only)|.001257579216|10|11|
|2|.001255473660|10|11|
|28|.001228729497|10|11|
|86|.001172989775|10|12|
|233|.001052036547|10|13|
|466|.000904249952|11|13|

The original q/32 switching estimate first excludes unit energy at k=12. A larger number of species weakens this particular certificate. At q=0 the angular noise can vanish and the cost bound degenerates. The free infinite spatial pole has aE=2 asinh(am/2). A signed loop expansion or fermion determinant lacks this positive Poisson argument.

**Conditional neutral control.** For an axis-symmetric infinite-volume limit at equal pitch, take two distinguishable unit-mass species in the same sea. The pair response is the conditional product averaged over the full sea. The positive closed-loop expansion preserves the matched one-hop lower bound M₂≥2/9⁴ and M₀≥1/81. With N≤466 and q≥1/8 the uniform exponent is above 1/2000. Insert this in the [earlier shell estimate](../../LAW-0201/band.md) with α=1/4000 and Uⱼ=160 exp(α)(j+3)!/α^(j+4). The squared-shell error is bounded by 4(4a)⁴U₄/(24 a²M₂) for the tuned averaged-bubble pole. [Arb](scales.py) gives less than 10⁻¹⁰ at a≤2⁻⁸⁸ for both m=1.50,1.99 and P=1,2. Squared error and tuning rows use upper ticks of 10⁻²⁴ and energies use 10⁻¹² ticks. This analytically assumed resummation omits gauge correlations between repeated bubbles. It supplies no true neutral spectrum of the unmodified action.

[Perimeter bound and detector](screening.md) · [Replay](replay.sh)

**Status.** Lean verifies finite algebra and recurrences. Z3, exact arithmetic and Arb check the stated implications and enclosures. The path decomposition, determinant identities, integration, transfer positivity and spectral arguments are analytic reductions. No claim of a kernel-checked infinite-dimensional theorem is made. Time and distance are both prescribed by the lattice and its preparation. A fundamental metric giving the same records is allowed.
