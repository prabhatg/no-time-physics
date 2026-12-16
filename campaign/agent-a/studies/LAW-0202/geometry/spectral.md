# Smooth spectral counting ties lapse and shear to the electric measurement

[Forecast](plan.md) · [Transmission and contact tests](extension.md) · [Profile challenge](smooth.md) · [Exact algebra](Stress.lean) · [SMT](guard.py)

**Conditional analytic result with certified finite tests.** Replace the [integer radial mesh](README.md) by an invariant count in the entire supplied four-dimensional metric, including the time direction. At diffusion area a² the free scalar trace counts flat proper four-volume in units (4πa²)². This changes the cutoff, field content and spatial regulator together. The current and gravitational Hessians now come from the same matter determinant. There is still no derivation of the metric, physical lapse or absolute scale.

## Hessian

Use ds²=dz²+Σᵢ exp(2bᵢ(z)) dxᵢ² with i=0,1,2 and Euclidean time x₀. Measure lapse n=b₀ and transverse isotropic σ=b₁=b₂, or shear b₁=−b₂=u. Proper radial coordinate z is held fixed. Its reparametrization has no effect on this invariant continuum trace. Take two complex scalars and one Dirac field of mass one and unit electric charge with the same proper-time profile W(τ) including exp(−τ). The sharp rule sets W to zero below τ=a². In the real part of the effective action each scalar contributes −∫W Tr exp(−τK) dτ/τ and the Dirac contributes the opposite with factor 1/2, tracing all four spins. No independent bare gravitational or gauge term is added. Flat terms cancel before integration for constant b. Per individual component the extensive volume has the lapse/scale derivatives 1:3 when all three spatial directions are scaled uniformly.

Conjugate by exp(Σ bᵢ/2) to flat measure. Write S=Σ bᵢ and U=Σ pᵢ² exp(−2bᵢ). Separating momenta pᵢ in the flat directions gives the mass-free operators

    K_s=−∂z²+U+S″/2+S′²/4,
    K_f=−∂z²+U+i Σ γz γᵢ pᵢ exp(−bᵢ)bᵢ′.

The rescaled Dirac operator is γz∂z+i Σγᵢ pᵢ exp(−bᵢ). Its negative square gives K_f. At external squared momentum Q=k², the scalar first vertices are −2pᵢ²−Q/2 and the second are 4δᵢⱼpᵢ²+Q/2. For spinors replace −Q/2 by −kγzγᵢpᵢ in the first derivative and omit Q/2 from the spin-traced second. In the vertex product at opposite transfers the spin terms add Qδᵢⱼpᵢ². The contact derivative of the spin piece has zero spin trace.

Duhamel differentiation gives a second-vertex contact minus τ times the ordered pair average. The radial Gaussian shift contributes F(x)=∫₀¹exp[−x v(1−v)]dv at x=τQ. The transverse Gaussian has ⟨pᵢ²⟩=1/(2τ) and 4⟨pᵢ²pⱼ²⟩=(1+2δᵢⱼ)/τ². In units of W dτ/(16π²τ²), each scalar Hessian equals

    2δᵢⱼ/τ + Q/2 − F[(1+2δᵢⱼ)/τ+Q+τQ²/4].

The corresponding operator with spin averaged gives 2δᵢⱼ/τ−F[(1+2δᵢⱼ)/τ+Qδᵢⱼ/2]. Twice the difference is Q[1−2F−xF/2+δᵢⱼF]. For a transverse photon, replacing pᵢ by pᵢ+Aᵢ cancels the orbital vertices, leaving 2QF from the spin term. The off-diagonal complex scalar mass-squared source has a negative pair coefficient with magnitude F. Thus Z equals twice the neutral bubble. This fixes neither the auxiliary cost nor a composite gravitational vertex.

Let dλ=W dτ/(8π²τ²). The paired shear Hessian divided by Q is A, the mixed lapse–scale Hessian divided by Q is B, and the transverse photon inverse divided by Q is Z, all per copy. Then

    A(Q) = ∫F dλ,    Z(Q)=∫τF dλ,
    B(Q) = A(0)−2A(Q)−Q Z(Q)/2 = 2Q A′(Q)−A(Q).

The last equality uses 2xF′=1−F−xF/2 by integrating the derivative of (v−1/2)exp[−xv(1−v)]. In particular A=A(0)−(Q/2)∫₀¹ b² Z(Qb²) db. This agrees with the equivalent [earlier tensor relation](../../LAW-0201/gravity/README.md) when that dispersion representation applies. B/A is strictly below −1 at every Q>0 for positive weight and tends to −1 at long wavelength. The first relative correction is −Q Z(0)/(3A(0)) when the moments exist. The corresponding inverse G is 4πNA(0) and e²=1/[NZ(0)] for N copies.

For one scalar alone, after removal of the homogeneous term, use A_s=∫∫₀¹(1−2v)²exp[−xv(1−v)]dv dλ. This follows from the same integration by parts. Then B_s=(A_s+A(0))/2−A−QZ/4. At zero transfer A_s=A(0)/3 and B_s=−A_s.

## Interval tests and transmission

[Sharp results](heat.csv) list inverse pitch t, N, soft readings and two charge decisions, then t,16Q and finite readings. Noninteger observables use lower 10⁻¹⁰ ticks here and in radial.csv and rounded.csv. [Arb](heat.py) integrates the profile analytically as E₂(a²[1+Qv(1−v)])/a² and E₁ of the same argument, with Eₙ(y)=∫₁^∞ exp(−yr)r^(−n) dr. A positive-real gate protects the complex integration domain. It independently tests the derivative form of B. All nearest integer choices pass the 1% charge test against 1/8. Keeping N=280 from t=4 fails at all other pitches. At t=8, N=176, both k=1/4 and 1/2 pass the 1% ratio and shear variation gates. B/A is about −1.001258 and −1.004991. At t=16, N=127 the k=1 test passes too. No k=2 row passes the ratio.

[Ordered product](radial.py) uses M=4,16,64 subdivisions of the heat loop, alternating radial diffusion and the transverse potential including derivative vertices. Cyclically counting insertion separations replaces F by the mean over v=j/M, including coincident insertion with weight 1/M. Thus A and Z rise above exact values by strict convexity in v. The first expression for B still holds. [Relative readings](radial.csv) use the unmodified charge identity in the transverse channel only. Finite splitting may affect longitudinal identities. A common translation cancels between opposite insertions.

[Transmission](transmission.py) independently compares integer transverse modes at pitch unit a, L=32a and twists 0 and 1/2 on both axes. Use a mode vector of amplitudes √w with w=exp(−a²[p₁²exp(−2u)+p₂²exp(2u)]) or w the indicator that the same quadratic form is ≤1. The diagonal layer transfer has entries (w₁w₂)^(1/4) times the phase of the spatial registration shift. Normalized squared Frobenius transmission is the inner product of the two count amplitudes divided by their norms. A half-cell spatial translation changes phases only. This diagnostic differs from a coherent amplitude sum. In the continuous transverse integral both laws have the same total count. For a jump h in u the Gaussian overlap is sech h by elementary integration. The hard overlap is 4 atan(exp(−|h|))/π by integrating the smaller radial reach of two ellipses over one octant. Loss is respectively quadratic and linear.

[Finite table](transmission.csv) reports tori truncated at |n+twist|≤56 and lower ticks 10⁻¹² with two-tick upper padding. A first window of 32 missed a 10⁻¹⁴ comparison by up to 3.65×10⁻¹² at h=1/2. The larger finite sums pass. The initial single-tick check straddled exact rational endpoints and a squared interval through zero required explicit multiplication. The second table sums per-link loss divided by total squared jump on u=cos(kz)/4 over length 8π. At 64 and 128 samples, either radial half-step alignment and k=1/4 or 1/2, Gaussian ratios are within .001 of .5. Hard ratios range from 14 to 75. This transverse overlap check has no control over the full interacting transfer.

## A universal cutoff conflict

**Analytic exclusion.** For any nonnegative W with finite positive A(0) and finite single-species vacuum integral ∫dλ/τ, the electric response approaches its high-Q limit from the wrong side for an unsubtracted positive Stieltjes kernel. Indeed g(x)=xF(x) tends to two and x[g(x)−2] tends to four. To see both limits write F=2∫₀^(1/4) exp(−xs)/√(1−4s) ds. On [0,1/8] the integrand factor has expansion 1+2s+O(s²) with bounded remainder coefficient. The rest is exponentially small. Continuity and both limits permit dominated convergence, giving

    Q Z → 2A(0),    Q[Q Z−2A(0)] → 4∫dλ/τ > 0.

Positive spectral mixtures of 1/(s+Q) instead approach their finite QZ limit monotonically from below. The finite individual vacuum assumption matters even though the paired contribution cancels. For sharp heat counting each Q=64/a² violates positivity. The tangent bound 1+2s for the square-root factor gives xg(x)≥2x+4−(3x+4)exp(−x/4), strictly above 2x for x≥64.

**Certified contact correction.** The asymptotic propagator contact C=1/[2NA(0)] is 2πG. It fails as a global lower bound for sharp counting. But D=1/(NQZ)≥.7783618883 C for all these nonnegative profiles. At a stationary point of g one must have g=2x/(x−2), x>2. The comparison curve is strictly decreasing so every crossing is upward relative to it, proving uniqueness given opposite endpoint signs. [Arb bisection](peak.py) uses F=₁F₁(1,3/2,−x/4) to enclose the peak. [Peak log](peak.log) has ticks of 10⁻¹⁰. The first Z3 test using independently rounded bounds missed by one last tick, retained here with the weaker outward bound. Also Z≤Z(0), so the soft-charge switching premise still holds in a Gaussian application.

**Exploratory alternative.** For W=exp(−τ)[τ/(τ+a²)]^(3/2) the single-species integral diverges. Paired subtraction before integration gives finite A(0) and Z(0). The [mass transform](../../LAW-0201/kernel/README.md) gives positive collective ρ(u)=√(1−1/u) exp[−a²(u−1)]. Use Z=∫ρ du/(u+Q/4)/(8π²) and A=2∫ρ atan(r)/r du/(8π²) for r=√(Q/(4u)), from the photon relation above. [Intervals](rounded.py) use u=1+y²/a², truncating at y=12 with unnormalized tail ≤exp(−144)/a². [Results](rounded.csv) recover the charge and two longest-wave tests at t=4 but retain a k=2 failure even at t=16. The [separate-current and stress obstructions](../../LAW-0201/kernel/README.md) still apply if interpreted through the common signed mass law. No positive microscopic theory is established.
