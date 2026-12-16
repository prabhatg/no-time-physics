# A temporal lattice exposes two different limits

**Conditional exclusion, with certified bounds.** A positive induced photon can leave finite electric work and still destroy the motion of a local charged probe. At fixed spatial pitch the induced contact suppresses a charged spatial hop. Even allowing a second, oppositely charged line to travel with it, the neutral bubble becomes spatially local as the temporal pitch vanishes. The tuned pole has speed below .07 at P=1,2 in all 108 fine-time cases.

**Conditional recovery with a separate failure.** On the infinite lattice with *equal* spacetime pitches tending to zero, cubic symmetry and a path estimate instead give a mobile neutral pole of unit limiting speed when its contact is tuned to criticality. The unresummed charge lines and bubble then have no visible finite-energy propagation on the tested contours. A relativistic composite can coexist here with the loss of the intended constituent spectrum. The two limits cannot be interchanged on this evidence.

**Gravity consequence.** If the input contact equals 2πG, a visible finite reference energy E in the isotropic limit requires G≤11a³E at sufficiently small a. This is a necessary bound for the unsubtracted test lines, including the reference cost. It leaves renormalized mass differences open.

[Initial plan](plan.md) · [Second limit](isotropic.md) · [Lean](Hops.lean) · [Z3 and exact checks](verify.py) · [Spectral integration](moments.py) · [Time bounds](cost.py) · [Switching constants](iso.py) · [Free control](control.py)

## Positive reservoir and charged probes

This independent physical challenge takes the parent spectral law as input. It realizes that law by polarizable Gaussian modes at quadratic order. The modes are not derived from a microscopic charged determinant. Test particles feel the field to all orders on each pair of lines, including coincident vertices, all time orderings, backwards hops and recoil. Their vacuum loops do not change the bath. The subsequent neutral resummation is defined with the *averaged* bubble. Photon correlations between distinct bubbles, an identification of these probes with the inducing species and a positive interacting completion are open.

Use a Euclidean hypercubic regulator. Put h and a into the action **before** integrating any fields. For the first test use infinite time, a=2π/W on a periodic spatial cube of W sites per direction. Write d for the forward difference divided by the pitch in the corresponding direction, F=dA and X the positive scalar lattice Laplacian with symbol Σ 4sin²(qᵢaᵢ/2)/aᵢ². The field A is noncompact, with compact matter phases exp(i aᵢ Aᵢ). For N copies define

    ρ(u)=√(1−1/u) [1+(u−1)/L²]^(−p),   u≥1,
    κ(u)=N ρ(u)/(2π²),    p=j/4,    L=8,16,64,    j=5,6,8.

For each u and antisymmetric component i<j take a real Gaussian variable Pᵢⱼ(u) with operator X+4u and Fourier source i√κ Fᵢⱼ. The imaginary term is a characteristic function. In the alternative integration order A imposes a divergence constraint on the real Gaussian variables with the Wilson current as source. Gaussian elimination gives

    S_eff = ½ Σ_{i<j} (Fᵢⱼ, Z_N(X) Fᵢⱼ),    Z_N(X)=∫ κ(u)/(X+4u) du,
    D(X) = 1/[X Z_N(X)] ≥ C = 1/∫κ > 0.

Inner products include cell volume ha³. This Z_N is N times the parent per-copy Z. There is no bare Maxwell term. A positive bare electric and magnetic addition degenerates this constant lower bound to zero. The integrals can be obtained by positive quadrature and limits. For finite positive quadrature, X Z_N has derivative Σ 4uκ/(X+4u)²>0 between its poles, a zero at X=0 and one between each pair of negative poles. Thus D is a contact plus positive simple poles, including a massless one of residue 1/Z_N(0). The transverse free temporal modes have positive exponential kernels. A spatial momentum k on the photon branch has energy 2 asinh(h |k̂|/2)/h with k̂ᵢ=2sin(akᵢ/2)/a. Its low-energy speed is one. This construction uses an externally specified spectral density, canonical Euclidean time, pitch, source and vacuum. A fundamental metric remains compatible.

Gauge transformations telescope on every path. A unit current J counts oriented link traversals and the physical density on a link is aᵢ Jᵢ/(ha³). The closed contour is exactly conserved, so it sees only the transverse inverse. Integrating the Gaussian field gives a nonnegative factor at most

    exp[−C Σ_links aᵢ² Jᵢ² /(2ha³)].

Apply this on a finite periodic spacetime first. Integrating compact global holonomies annihilates nonzero net winding. Surviving closed contours have zero average current, so no deleted zero-mode norm is needed. Take the infinite temporal limit for finite paths, then sum by absolute convergence. A vanishing Wilson factor from an infrared limit also obeys the bound. For a single link, differentiation of the compact hopping exponential gives i aᵢ Jᵢ and −aᵢ² Jᵢ² on the same term. Omitting the second derivative changes the action.

Set N to the nearest integer to target/Z₁(0), target=8 or 4. The asymptotic static work for an opposite pair separated by m=1,2 links is

    Σ_{q≠0} [1−cos(m a q₁)] D(|q̂|²)/(2π)³.

This is the stationary work, or the coefficient of duration in minus the log of a rectangle with the uniform spatial source mode removed. At fixed lattice pitches the two long sides select zero frequency. End segments cost only a bounded term for nonzero spatial momentum. At zero spatial momentum the two end currents can contribute to the duration coefficient on a finite torus because of the free electric zero mode. For the stated work readings we project the source onto nonzero spatial momenta when defining the work, or equivalently use stationary neutral density probes without spatial closing segments. We retain the spatial zero mode for all propagation bounds. At L=16,p=3/2 and target 8 the work pairs are (.032848,.039799), (.087223,.103044), (.274289,.313783) at W=8,16,32, rounded to .000001. The distances change with W. No point-charge continuum work is claimed. A direct unprojected rectangular probe at fixed duration has mean at most exp[−m C/(a h)] from its end segments, so an end-cost subtraction or another detector is important.

[Arb complex-ball integration](moments.log) uses q=1−z², u=1+L²(q⁻⁴−1), z∈[0,1]. The Jacobian times density becomes 8L³ z² q^{j−5}√[(1+q)(1+q²)]/√[q⁴+L² z²(1+q)(1+q²)]. Sum lines give L,j,target,N and lower 10⁻¹⁰ ticks of Z₁(0), 1/Z_N(0), C. Work lines give L,j,target,W and both works in the same ticks. Upper endpoints are one tick higher.

## Fixed space, refined duration

Use the unit-mass complex tag operator K_A=1+Σ d_A†d_A with link phases above. Its inverse has an absolutely convergent walk expansion from the strictly dominant diagonal 1+2/h²+6/a². Products of positive hopping weights multiply Wilson phases. Let

    U(x,n)=⟨|K_A⁻¹((0,0),(x,n))|²⟩,
    B(P,E)=h⁻¹ Σ_{x,n} cos(P·x) cosh(hEn) U(x,n).

An overall spatial normalization has been absorbed into the auxiliary cost. This bubble probes two distinguishable, equally charged flavors and their conjugate. Reflection symmetry is used. Let b=6/a² and M=√(1+b). At zero field summing a single tag over all spatial endpoints gives the temporal inverse D₁. Paths omitting spatial hops give D_M at x=0. The exact temporal inverses are

    D_m(n)=g_m exp(−t_m |n|),   g_m=h/[m√(4+h²m²)],    t_m=2 asinh(hm/2).

The no-spatial-hop pair has unit phase, since time backtracks cancel. It contributes D_M(n)². Consider all other pairs and write g=g₁,t=t₁. If no two spatial hops share a time slice, a spatial link is uncompensated. Its cost is at least χ=C/(2ah). Otherwise bound the factor by one and mark any two spatial hops at the same time i. Drop the endpoint coincidence constraint. A marked hop at i inserts b D₁(i)D₁(n−i) after spatial summation. Two ordered hops along one path insert b²g D₁(i)D₁(n−i). For one mark in each path use D₁(i)D₁(n−i)≤g D₁(n). There are two same-path possibilities and one split possibility. The geometric sum over i is g D₁(n)(|n|+coth t). Thus

    Σ_x |U(x,n)−δ_{x0} D_M(n)²|
       ≤ D₁(n)² [exp(−χ)+3b²g²(|n|+coth t)].

For a charged line closed by a fixed shortest spatial string at time 0 and a static temporal reference, nonzero separation requires a mark at zero or pays exp(−χ). The upper bound is D₁(n)[b g+exp(−χ)]. This is a charged-line diagnostic, not the mass of a free isolated charge on a torus.

Multiply the pair inequality by cosh(hEn)/h and sum. For the derivative include another h|n|. Both bounds go to zero uniformly on compact energy intervals below 2 at fixed a. Denote them R(E),R′(E), the latter a bound on absolute derivative error. Put B_M=h⁻¹Σ D_M² cosh. Set the inverse contact to B(0,E₀) at E₀=1.50 or 1.99 and define the pole by B(P,E)=B(0,E₀). Below E₀ a crossing is impossible by nonnegativity of U. For E₁=E₀+.001 require

    B_M(E₁)−B_M(E₀)>R(E₁)+R(E₀),     B_M′(E₀)>R′(E₁).

These certify the first root with positive slope in [E₀,E₁], uniformly in P and the spatial period. Every dyadic h=2⁻ᵏ, k=4…80, was checked. [Decisions](cost.log) list L,j,target,W,1000E₀, first successful k, number of earlier inconclusive k, last successful k. The first successful k ranges from 29 to 57. At k=48 the W=32 shallow test failed to certify. At k=60 all pass including the worst contact floor. The derived speeds √(E²−E₀²)/P are below .064 at P=1 and .032 at P=2. The [zero-charge control](control.log) has B(P,E₁)<B(0,E₀) in all twelve tests. The independent free-mode sum gives W,P,1000E₀ and 10⁻¹⁰ ticks of the rest bubble and relative residual.

The coupled bubble is analytic below 2t₁/h by the free walk majorant. The final transfer lines in cost.log give W,1000E₀,P and 10⁻¹⁰ upper speed and lower reference deficit ratio using (2t₁/h−E₁)/(√(4+P²)−√(E₀²+P²)). This is an analyticity bound with bare reference. There is no measured dressed two-charge threshold here. The small box fails localization. The same exclusion holds on side 32π at the same pitches, where nominal κℓ=32π√(1−E₀²/4)>10 for both contacts. This does not require extrapolating in volume.

## Isotropic refinement and the cost of recovering a mobile composite

**Analytic path reduction, Lean algebra and certified constants.** Take infinite volume and h=a. Define H_A=K_A⁻¹/a² and V(n)=⟨|H_A(0,n)|²⟩, n∈ℤ⁴. At zero field H₀ is a simple symmetric random walk summed over lengths l with weight [8/(8+a²)]ˡ/(8+a²). H₀(n)≤H₀(0)<1. Indeed the Fourier integrand is bounded by π²/(4|p|²) on the momentum cube, whose integral over the enclosing radius-2π ball divided by (2π)⁴ is π²/16. The closed-loop Gaussian factor is now bounded by exp[−d ΣJ²] with d=C/(2a²).

Choose an oriented axis on which n has coordinate r=‖n‖∞. For one path retain its skeleton at even steps. Let k=⌊r/4⌋. For j=0,…,k−1 inspect the two steps immediately after the first even step reaching coordinate ≥4j. The start is at 4j or 4j+1. Every path reaching the endpoint has enough steps to include the blocks, including odd lengths. Distinct inspected blocks do not overlap in time. A block has orthogonal steps with probability 48/64. Given its two-step endpoint displacement in that case, the two routes are equally likely. Swapping them does not affect the skeleton, selection of other blocks or the suffix. In each orthogonal block mark an edge of the first alternative absent from the second. Its coordinate range lies in [4j−1,4j+2], disjoint from other inspected turns. For fixed other steps and fixed second path, the selected current changes by one. At most one choice has zero current. Bounding by the contact on these edges alone gives an average factor ≤(1+exp(−d))/2 per turn, independently of how other links are traversed.

Sum the suffix after the last inspected block by H₀≤1, and drop the prefix killing factors. For an ordinary infinite walk the next two directions at each of these stopping times are fresh. Equivalently sum recursively over first hit prefixes whose probabilities total at most one. This gives

    θ=1−(3/8)(1−exp(−d)),   V(n)≤θ^⌊r/4⌋.

Here the second path summed freely contributes another H₀≤1. The same bound applies to one H_A with a fixed Wilson return contour. It need not hold if a dressing or its cost depends on the first path. For every tested reservoir C≥.0000140127. At a≤2⁻¹⁰, θ<.626 and V(n)≤2 exp(−r/20). Thus a straight-reference charged record and the unresummed bubble have no energy singularity below 1/(20a) from their Euclidean transforms. The bound concerns visible spectral weight in these observables and does not assert a bulk charged superselection gap.

Now B_a(P,E)=Σ V(n) cos(a P n₁) cosh(a E n₀), using an axial momentum. The field and tag measure are invariant under all four axis permutations and reflections. Let M₂=Σ n₀² V(n)=Σ n₁² V(n) and M₀=Σ V(n). A direct matched pair of one-hop paths yields M₂≥2/9⁴, and M₀≥1/81 from zero length. The max-norm shell has 64r³+16r sites. For P≤2, 0≤E≤3,

    B_a(P,E) = M₀ + a² M₂(E²−P²)/2 + remainder,
    |remainder|, |∂_E remainder| ≤ R₄=(4a)⁴ U₄/24,
    U_j=160 exp(.04)(j+3)!/.04^(j+4).

Expand the real part of cosh[a(E n₀+i P n₁)] and use |E n₀+i P n₁|≤4r. The derivative bound uses 4³/6=4⁴/24. The shell majorant follows by integrating x^(j+3) exp(−.04 x) from r to r+1, using .05−4a>.04. In particular M₂≤U₂.

Set the contact to B_a(0,E₀) as before. The pole obeys

    |E²−P²−E₀²| ≤ 4R₄/(a² M₂).

The opposite-sign test on the two endpoints follows from this Taylor bound and the slope is positive at all E≥E₀ up to 3 when R₄<a² M₂/2. Nonnegative V excludes an earlier root. [Arb constants](iso.log) certify a squared-shell error below 2.27×10⁻⁷ at a=2⁻⁴⁸ for mass 1.50 and 1.99, P=1 and 2. The same inequalities hold for smaller a. This conservative envelope does not resolve ordinary coarse spacings. The relative tuning |B_a(0,E₀)−M₀|/M₀ is bounded by 81(2a²U₂+R₄), less than 10⁻¹² there. The pole is defined by the quadratic bubble resummation. This does not certify a globally stable auxiliary potential or an isolated mobile pair of finite-mass constituents. The vanishing constituent signal, tuning and exact input equality of pitches are the costs of this recovery.

## Running with the gravitational scale

[Follow-up plan](gravity.md) · [Z3 and Arb](gravity.py) · [Rate bounds](gravity.log)

**Certified necessary scaling under the path reduction.** For a single charge with a fixed Wilson return contour, or for the unresummed neutral bubble, let E be an energy visible in temporal decay. No positive spectral weight can occur below −log θ/(4a) in these records. Indeed the path envelope bounds the signal by a constant times exp[(log θ) |t|/(4a)]. Summing a spatial Fourier component costs at most polynomial growth from shells, which cannot lower this exponential rate. The argument requires an unsubtracted energy reference. For the charged line this includes the cost of the reference itself. It does not constrain an energy inferred by subtracting a divergent perimeter cost.

The bound holds for any nonnegative bare mass squared, by domination by the massless infinite-volume walk, and for any finite positive C(a). At a=1/1024 the common floor over all 18 settings gives E>120.22. For finite E as a→0 it is necessary that

    4aE ≥ −log θ ≥ 1−θ = 3(1−exp(−d))/8 ≥ 3d/[8(1+d)],    d=C(a)/(2a²).

With the parent [minimal induced coefficient](../kernel/contact.md) C=2πG and 32aE<3,

    G ≤ 32a³ E/[π(3−32aE)].

For 16aE≤1 this implies G≤11a³E. Thus even running the spectral law cannot hold both a finite nonzero minimal G and a visible finite reference energy under these assumptions. The result relates the contact of the input covariant spectrum to its induced Einstein coefficient. It does not compute a lattice gravitational action. The gauge measure here is Gaussian, with the temporal and spatial regulator acting on the same polarizable fields. A change in constituent feedback, charge dressing, curvature coupling, anisotropic regulator or bare gauge dynamics can invalidate the inference. In particular this is no exclusion of a physical gravitational theory outside this realization. The additional comparison reads the parent's scales.csv and independently matches its nine D∞ and e² values in 10⁻⁹ ticks.

## Checks and limitations

Run bash replay.sh. [Lean](Hops.lean) checks the finite Ward telescope, switching, separation, recurrence and shell algebra. [Z3 and exact checks](verify.py) test signs, temporal identities, independent spectral moment brackets and all ordered two-step blocks. The first hand count omitted half of the orthogonal cases. Enumeration rejected that count and the corrected probability is 48/64. An initial temporal sum used a single decay exponent where two lines require twice the exponent. The endpoint guard rejected it. The listed calculations use the corrected expression. Fourier integration, Gaussian elimination, stopping-time reduction and continuum limits are analytical arguments. The numerical certificates apply to their stated inequalities. The temporal refinement is a separate probe of the proposed field and does not rederive the spectral density, fermion vertex or metric from the tags. No absolute unit or fundamental arrow follows.
