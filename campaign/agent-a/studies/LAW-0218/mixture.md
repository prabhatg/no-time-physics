# A counterexample to the universal small-turn conjecture

[Protocol](plan.md) · [Sharpness extension](extension.md) · [Finite cost](cost-plan.md) · [Intervals and Z3](checks.log) · [Noise proofs](Noise.lean) · [Cost proofs](Cost.lean)

**Decision.** The boost dichotomy is compatible with enough small turns for finite noise. At a typical event the probability of a turn in the specified shrinking window can be of order s^(7/4), larger than s². The example is stationary and Poincaré invariant but has an observable global density fluctuation. Within a broader family of mixtures an ordinary 7/3 count moment rules out the repair. No general statement that all ergodic processes fail is warranted.

## Necessary noise criterion for any order

Consider a locally finite order embedded in flat 3+1 space. Use a typical event as the middle site under the event-conditioned (Palm) probability. In one detector frame take the time depths of both future-directed null increments in [1,2]. Write A for their total squared interval. The continuum kernel L=δ₊(x²)/(2π) gives radial weight u du and uniform spatial directions. At depths u,v, the fraction with 0<A≤s≤1 is s/(4uv) by integration of the angular cosine. Hence the required integrated mass of L⊗L there is s/4. This test requires access to intermediate sites. The same argument applies to endpoint rooting with its own occupancy probability.

Let V be the sum of absolute path weights over both full bands for one fixed apparatus. For any bin I let X be its part of V and Y indicate the existence of at least one admissible path. Write P=E Y. Even signed or complex weights agreeing on the joint mean require E[XY]≥m, the target magnitude in I. [Noise.cost](Noise.lean) verifies by integrating a square that

    E[V²] ≥ E[X²] ≥ m²/P.

Zero P with m>0 is impossible. In fact m²≤P E[V²Y]. The last expectation tends to zero for I=(0,s] as s↓0 if V is square integrable. Local finiteness leaves just finitely many positive A per realization. [Noise.vanishing and strictRate](Noise.lean) prove the dominated limit and implication along arbitrary sequences. **P/s² must tend to infinity.** A lower bound by a constant times s² is insufficient.

For disjoint bins Iⱼ=(sⱼ/2,sⱼ] with sⱼ=2⁻ʲ and j≥0, the mⱼ are sⱼ/8. Since ΣXⱼ²≤V² pointwise, [Noise.budget](Noise.lean) gives the still stronger test

    Σ sⱼ² / Pⱼ ≤ 64 E[V²].

For example, Pⱼ growing relative to sⱼ² only linearly in j is insufficient. No independence between bins, positive path law or lattice assumption enters this argument. If only the mean at the endpoint is specified, the identification of mⱼ with an actual two-step signal is an extra assumption.

## One stationary model

**Analytical construction.** Draw the [LAW-0217 hard chart](../LAW-0217/chart.md) of primitive ambient null rays with heights 1 to 2. It has ordinary unscaled density λ₀≈1.63766026526 and Palm height law b³ db/Z, Z=15/4. Scale all four chart coordinates by r and keep sites independently with probability h=min(r,1). Use a single r for each entire realization. Write f(r)=r^α for r≤1, r⁻¹⁰ above one. The quoted example uses α=5/2. Define two probability densities

    ordinary     f(r) r⁴/(H h),          H=1/(α+4)+1/5,
    at a site    p(r)=f(r)/B,           B=1/(α+1)+1/9.

The second follows by biasing by the conditional density λᵣ=λ₀h/r⁴. The order is translation stationary and Lorentz invariant. Each fixed-scale law is mixing. Their mixture is not, as measured below. The hidden scale is supplied to transmitters. All steps refer to one configuration with no renewed randomness between steps.

At a typical root the mean saturated sheet at scale r is c₀ h/r² times the future null delta, with c₀=.756805933525… . A weight r²/(2πc₀h) calibrates L at every scale. This selected law uses saturation labels. A bounded depth-T cone contains O(1+(T/r)²) unthinned saturated neighbors by packing. For r near zero the thinned binomial second moment times squared weight stays bounded. For large r the unthinned degree is uniformly bounded, with mean O(r⁻²), so even an O(r⁴) squared weight is integrable under the tail.

## The two-step density and its exact normalization

Keep saturated adjacent edges whose outer lifts have pairing −1. Their chart chord square is 2/(ac), a,c the endpoint heights. With middle height b, [the corrected orbital law](orbit/README.md) has coefficient F=2C₀, where C₀≈.521269392989 is the primitive transverse coefficient, distinct from c₀. Relative to two unnormalized forward sheets, the physical density after scaling and thinning is

    D(A) = F/Z ∫_[1,2]³ abc da db dc ∫ p(r) h(r)² r⁻² δ(A−2r²/(ac)) dr.

Two sheets cost r⁻⁴ and the additional delta supplies r². The Jacobian at r*=√(Aac/2) is ac/(4r*). All heights occur. For 0<A≤1/2 the integral is exactly

    D(A) = K A^γ,     γ=(α−1)/2,
    K = F (3/2) [(2^(3+γ)−1)/(3+γ)]² / (4 Z B 2^γ).

Away from zero D is finite, continuous and positive, bounded below on compact positive ranges. Set the net weight on a selected pair to 1/(4π²D(A)). This replaces the product of single weights via a turn multiplier, zero on rejected turns. The complete two-step joint mean is L⊗L. No calibration is repeated when the inserted probe changes. The conditional response at a fixed r has support only on [r²/2,2r²], so one realization alone cannot reproduce that mean.

**Independent check of the factor corrected in this study.** Root at height a. The [n=−1 shear density](../LAW-0217/intensity.md) supplies c²/a times δ(A−2/(ac)) dc in the unscaled chart. The endpoints span a unimodular hyperbolic plane. The primitive orthogonal middle lift in its Lorentz complement has mean C₀ δ(q²) in four remaining coordinates, including both sheets. In six coordinates insert the two orthogonality deltas with unit Jacobian. Substitution of height b and x gives (b³/2)·4/(acb²)=2b/(ac) times the two chart null sheets. Multiplying by a³/Z gives 2C₀ abc/Z, in agreement with the full Gram calculation. The original F in LAW-0217 would double the raw path measure.

## Occupancy is of order s^(7/4)

Take 0<s≤1/2 and the two depth bands above. With α=5/2, γ=3/4. Let Nₛ count the selected paths. [Arb](checks.log) encloses K≈1.72305583 and

    E Nₛ = π² ∫₀ˢ D(A)dA = 9.71764537… s^(7/4).

For a middle root, conditional on the unthinned geometry, the following bound needs no independence of directions. Nonzero counts require r≤√(2s)≤1. On either side, distinct directions have Euclidean chord separation on the unit sphere at least r/(2√2), by the chart gap and depths ≤2. One saturated lift per directed ray survives the unit-width height band almost surely. A cap of chord radius r/(4√2) has area πr²/32, so at most 128/r² directions occur per side. A unit turn has chord distance ≤√2 r on the sphere. Packing the smaller caps around partners gives at most 81 per first arrow and likewise in reverse. Thus there are at most 10368/r² candidate pairs. For each thinned path, pairs sharing a site outside the root cost at most 162r in conditional expected additional paths, disjoint ones at most 10368. The diagonal adds one. This gives E[Nₛ²]≤10531 E Nₛ.

[Cost.occupancy](Cost.lean) and Cauchy then give, including if all other admissible null turns are added,

    E Nₛ /10531 ≤ Pr(Nₛ>0) ≤ Pr(any such turn) ≤ (2s)^(7/4)/(3.5 B).

The last bound uses the necessary scale and Palm law. It applies to every actual path with the prescribed depths and chord in (0,s]. This explicitly refutes o(s²) for stationary invariant processes, without relying on an unbounded normalization or an infinite density. The [partner dichotomy](../LAW-0217/partners.md) concerns total degree, a different statistic.

The expected sum of the **squares** of selected weights in this gate is ∫₀ˢ dA/(16π²D(A))≈.0147007981 s^(1/4). The second moment of the **sum** is finite too. At each small r the largest net pair weight is O(r^(1−α)) on the allowed chord range. The conditional thinned second count moment stays bounded. Hence the cost is controlled by ∫₀¹ r^(2−α) dr, finite precisely on the upper side α<3 for this family. At α≥3 the diagonal integral already diverges. The [endpoint and triple audit](variance/README.md) treats general bounded windows, including one arbitrarily short hop.

## What makes it observable?

**Analytical and certified constants.** For two bounded count windows W and W′ whose displacement tends to infinity, normalized count covariance tends to

    Cov(N_W,N_W′)/(E N_W E N_W′) → Var(λᵣ)/(E λᵣ)² ≈ 3.66698036.

Indeed conditional mixing gives the product of conditional means. Ordinary second moments give domination by conditional Cauchy. For α=5/2, E λᵣ=λ₀B/H≈1.83657552 and E λᵣ²=λ₀²(2+1/13)/H. The [hard chart](../LAW-0217/chart.md) at fixed scale gives zero in this limit. Independent constant-efficiency losses cancel from the normalized covariance for disjoint windows. Estimating this ensemble statistic requires independent preparations. At a single fixed r, increasing exposure converges to the local scale's law, with the missing chord bins still empty. No physical cosmological fluctuation or physical length follows.

## A sharp moment boundary for mixtures

**Analytical with Lean inequalities.** Allow any positive random dilation r with independently retained sites at any scale-dependent probability h. Include arbitrary additional path weights and memory. Require finite nonzero mean density. The count argument uses all null lifts before thinning. At a middle root and x=s/r², the expected number of available turns conditional on scale is at most C x (h/r)². To see this, apply the [two-band packing calculation](../LAW-0217/rare.md) to chart depths [1/r,2/r]. At fixed primitive multipliers m,l and outer heights b,c the transverse depth scales are b/(rm), c/(rl). Their minimum squared times their maximum squared gives b²c²/(r⁴m²l²). The angular cap costs s, the two thinning factors give h², and summing yields

    C = 96π C₀ ζ(2)² (3/2)/Z · (7/3)² < 927.

There is no support unless x≥1/2. Put a³=h/r. Using min(1,C x a⁶)≤2C x a⁴ from [Cost.oct](Cost.lean), the conditional probability of bin j obeys

    Pⱼ(r)/sⱼ² ≤ 2C (h/r⁴)^(4/3) / xⱼ.

On the supported dyadic scales the reciprocals of xⱼ sum to at most four. Thus ΣPⱼ/sⱼ² ≤ 8C E_site[(h/r⁴)^(4/3)]. The right side equals 8C E_ordinary[(λᵣ/λ₀)^(7/3)]/(E λᵣ/λ₀). Jensen conditional on scale bounds this by 8C times

    U = E[(N_W/(λ₀ |W|))^(7/3)] / (E λᵣ/λ₀)

for any fixed nonzero finite window. Together with the noise budget and [Cost.trade](Cost.lean), for J consecutive octave bins the following necessary condition results.

    E_site[V²] U ≥ J²/(512 C).

Here V is calibrated for L⊗L. For the physical coefficient −M₃ multiply the right side by M₃². This is a squared logarithm of the resolution range. Infinite resolution with finite absolute noise power is impossible if the 7/3 count moment is finite. The bound is vacuous for the mixture above at 7/3, as it must be.

For sharpness take any 2≤q<7/3 and choose 3q−4<α<3. The unthinned hard chart has finite local q-moment by [the cusp estimate](../LAW-0217/cusp/README.md). Tiling a scaled window by O(r⁻⁴) fixed boxes and using the L^q triangle inequality gives unthinned q-moment O(r⁻⁴q) at small r. Conditional on N unthinned sites, a binomial count has q-moment ≤const·[hN+(hN)^q], by its third moment when hN≤1 and the L³ bound otherwise. Therefore integration against the ordinary law at small r costs at most const·∫ r^(α+3−3q) dr, finite by construction. At large r a fixed box suffices. Conversely Jensen gives divergence at q≥(α+4)/3. The frozen example therefore has finite variance and a divergent moment already at **13/6**. The 7/3 boundary is sharp over this family of models, with different choices of α approaching it. It is not a universal bound for all Lorentz-invariant orders.
