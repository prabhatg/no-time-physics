# When does the weak gravity test constrain the rolling harmonic?

**VERIFIED mathematical result.** The full sphere-charge test at tree level has an exact limiting direction at *every* positive area ratio. Adding a decoupled gauge axion makes the test stricter. **CONDITIONAL counterexample.** A heavy trough and very high harmonics can pass the relaxed two-field test while allowing a Planck-scale effective period. **UNRESOLVED physics.** This needs extreme selectivity in the amplitudes. Nothing here derives a photon anomaly, a stabilized metric or a dark-energy potential. The manuscript stays on hold.

## The charge test

**CONDITIONAL conventions.** Use reduced Planck units for field lengths and decay constants. For the [LAW-0163 metric](../../LAW-0163/dynamics.md) take Tᵢ=tᵢ+i bᵢ, positive cover areas, fixed other fields and ℏ=1. With V proportional to t₁t₂(t₁+t₂) the real metric is half the Hessian of −log V. For displacement w,

$$
2\|w\|_G^2=(w_1/t_1)^2+(w_2/t_2)^2+[(w_1+w_2)/(t_1+t_2)]^2.
$$

**VERIFIED lattice.** By [LAW-0159](../../LAW-0159/physics/hidden-review.md) pullback large shifts are integer pairs differing by a multiple of three. Any sphere lifts to the cover, so a holomorphic sphere has nonnegative integral degrees q and phase 2πq·b. This only tests a sublattice of possible characters. Its action in the area approximation is S=2πq·t. Effective degrees alone do not guarantee an isolated curve, unsaturated determinant or nonzero potential.

**CONDITIONAL conjectures.** For charges ±2πq use the signed convex hull of canonical vectors ±2πG⁻¹ᐟ²q/S. Ask whether it contains the ball of radius 1/c, using c=1 and √(3/2) as *different* hypotheses. These correspond in one dimension to existence of a charge n with fS/|n| ≤ c. A stronger test demands the force-producing leading harmonic meet the inequality along the rolling direction. This is an extra assumption. Neither a universal numerical coefficient nor the admissibility of all instantons with extra zero modes is proven. See [Brown et al.](https://arxiv.org/abs/1503.04783) and the [Harlow et al. review](https://arxiv.org/abs/2201.08380).

**VERIFIED exact hull.** Each positive-charge vector is a convex combination of the two axis vectors with weights qᵢtᵢ/S times 2π. If both axes count, any multiples suffice. In the polar body the constraints become |wᵢ|≤tᵢ. The displayed metric bounds its squared radius by 3/2, attained at w=t. Thus the original hull inradius is √(2/3). Omitting axes cannot improve this. At equal areas the diagonal gives fS=√(3/2) for *every* geometric harmonic using that harmonic's own period. The unit criterion fails even with all spheres. For the relaxed criterion saturation is allowed only if equality counts.

**VERIFIED adversarial extension.** Add the orthogonal universal axion as in [LAW-0165](../../LAW-0165/axion/README.md), with angle θ and action B=8π² Re S for one gauge instanton. It adds squared length (dθ/B)²/2 and polar constraint |dθ|≤B. Pure gauge and sphere axes now have joint inradius 1/√2. Composite actions at least the sum of absolute constituent actions cannot improve this by convexity. Both proposed constants fail in this larger test. **UNRESOLVED** Whether the full theory supplies other instantons, metric corrections or a different conjectural bound. Projecting away a heavy QCD axion tests a smaller theory. This is no inconsistency theorem about the string vacuum.

## Alignment tested at the same height

**CONDITIONAL potential.** Following [Kim, Nilles and Peloso](https://arxiv.org/abs/hep-ph/0409138), take terms M⁴ exp(−Sᵢ)[1−cos(2πqᵢ·b)] with common phase origins and M=2×10²⁵ eV. This assumes a scalar-potential weight directly. A lone holomorphic exponential can lose its phase on taking an absolute square. For coefficient ρ=2.5×10⁻¹¹ eV⁴ the light action A=ln(M⁴/ρ) is 257.44324. The crest energy of this cosine is 2ρ. A crest normalized to ρ instead requires A+ln 2. The benchmark sets the order of the height.

**VERIFIED bound.** With heavy charge (a,b), light charge (m,n), nonzero determinant D=an−bm and heavy action ≤ A, the straight trough has tangent v=(b,−a). Then

$$
f_{\rm eff}=\frac{\|v\|_G}{2\pi |D|}\le
\frac{a t_1+b t_2}{2\pi t_1 t_2 |D|}
\le \frac{A}{4\pi^2 t_1 t_2}.
$$

The first inequality follows by bounding the first two squares of the metric together and the last separately by [(a t₁+b t₂)/(t₁t₂)]². Integrality gives |D|≥1. The bound also applies to any additional independent nonnegative sphere harmonic at action A in that trough. Thus f≥1 requires t₁t₂≤6.522. At equal areas t the first bound tightens by √(5/8), from 5(a²+b²)−2ab≤5(a+b)². With light degree d this gives f≤√(5/8)d²/A. At degree ten no such pair gives f above 0.308. An extra factor in the true quotient winding multiplies the number of cosine cycles by the same factor, leaving the local f unchanged.

**VERIFIED examples within those assumptions.** Choose (d−2,1),(d−1,1) and t=A/(2πd). Use [the inherited weak-coupling convention](../../LAW-0165/axion/README.md) gₛ²=t³/75. Numbers rounded from [enclosures](test.log). The slow-roll curvature parameter is evaluated at the isolated light cosine crest. The support is the largest charge-to-action projection on the canonical trough direction from these two terms.

| d | t | gₛ² | f effective | absolute ηV | support | cosine cycles per closed primitive winding |
|---|---|---|---|---|---|---|
| 10 | 4.09734 | 0.91716 | 0.24141 | 8.580 | 0.01609 | 1 |
| 21 | 1.95111 | 0.09903 | 1.21402 | 0.3393 | 0.003200 | 3 |

**VERIFIED finite stiffness check, exploratory.** At d=21 the heavy coefficient H is over 210913ρ. Resolve the light phase as w+κu with u the heavy phase and w the light phase along the trough. Normal motion is parallel to G⁻¹qₕ, giving κ=(qₗᵀG⁻¹qₕ)/(qₕᵀG⁻¹qₕ). At (u,w)=(0,π) the Hessian after minimizing u gives curvature −ρH/(H−ρκ²) in w. Relative enhancement is below 5.26×10⁻⁶ before any increased path length. This checks local static relaxation of the pair only.

**REFUTED pair alone.** The pair's support 1/(Af) falls short of both hull thresholds. **CONDITIONAL rival.** At d=21 add (24,0),(0,24) with the same weight law. They restore the relaxed two-field hull exactly. Their summed maximum absolute curvature in the fixed trough relative to the light peak curvature is

$$
24^2(1+19^2)\exp[-3A/21]<2.223\times10^{-11}.
$$

A primitive (0,1) term would instead give 19² exp(20A/21) greater than $10^{109}$. Its prefactor would have to be smaller than $10^{-110}$ of the nominal value to meet the ten-percent budget absent cancellation. This compares peak amplitudes over the trough. A single aligned phase can hide a derivative at one point.

**UNRESOLVED realization.** The charges pass an arithmetic test only. The higher multiples have the same action per charge as lower covers. No mechanism selectively keeps these four weights. In the [LAW-0160 protected prescription](../../LAW-0160/README.md) all positive bidegrees cancel in the singlet superpotential, including the desired terms. The Kähler shifts have no leading visible anomaly here. At t≈1.95 the classical metric itself requires scrutiny. The construction challenges a purely kinematic exclusion, without delivering the missing potential.

## Other escapes

**VERIFIED one-field counterexample in the effective theory.** At f=1 a unit charge requires S≤1 or ≤1.225. At the benchmark action A, the minimum WGC charge would be 258 or 211 respectively. Keep the primary cosine of charge one at A and add charge 300 at action 280. Both existence tests pass. Its fractional peak curvature 300² exp(A−280) lies between 1.43869 and 1.43870 times 10⁻⁵. The dominant-term test still fails. **REFUTED as a diagonal multi-cover** since that would have action 300A. A new instanton family is needed.

**CONDITIONAL monodromy test.** In a [Kaloper–Sorbo](https://arxiv.org/abs/0810.5346) branch take V=(Q+μϕ)²/2, with Q a flux integration constant and ϕ a canonical dimensionful field. A full axion period 2πf Mbar can be offset by a flux jump of magnitude 2πμf Mbar. With X=|ϕ+Q/μ|/Mbar, εV=2/X². For εV≤0.01 and V=ρ one needs X≥√200. At f=0.005 this means at least 450.15 periods of displacement relative to the quadratic minimum, μ≤2.054×10⁻³⁴ eV and flux step ≤1.571×10⁻⁸ eV². The displacement need not have been traversed since recombination. The periodic sector still needs S≤200 or ≤244.95 for a unit-charge WGC witness at this f. A unit harmonic at this prefactor would require S>A+ln(1/f²)≈268 to keep peak curvature below ρ/Mbar². **UNRESOLVED** A new flux coupling, suppression of these ripples, membrane stability and backreaction are all missing. The branch alone asserts no WGC solution and no photon coupling.

**VERIFIED replay.** Run bash replay.sh with Python 3.12.16 and z3-solver 4.15.4. [Protocol](protocol.md) and [additional tests](additional.md) are hashed. [Code](test.py) reuses the LAW-0165 rational π, log and square-root helpers. The exponential uses reciprocal Taylor sums at x/256 with a geometric remainder and outward rounding before powering. The direct large-fraction pass completed slowly. A short diagnostic retry timed out during the exponential. Outward rounding A at 20 places sped up the archived run. The log gives integer endpoints times the printed power. Z3 proves the metric inequalities and tests radial and harmonic controls. The polar-duality argument, physical assumptions and effective reduction are analytical. The decisive open test is a nonzero computed amplitude spectrum that passes the lower-mode curvature budget while retaining a color-null photon response.
