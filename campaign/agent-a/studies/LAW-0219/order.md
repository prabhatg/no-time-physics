# One mixing order at finite resolution

[Protocol](plan.md) · [Extension](extension.md) · [Proofs](Budget.lean) · [Construction](Chart.lean) · [Certificates](verify.log)

**Decision, analytical with proved inequalities and certified constants.** There is a stationary mixing order with finite ordinary count variance and finite absolute transfer noise for every prescribed finite number n of chord octaves. We give a single such law at each n, with fixed density across designs. On the specified class the optimal second moment grows as Θ(n²). A fixed law designed to cover infinitely many octaves must do worse than quadratic on growing prefixes. The distinction between designing for n and probing one fixed law is essential.

## Admissible dynamics and controls

Use the [primitive chart and Palm disintegration](../LAW-0217/chart.md) with positive heights, flat (+−−−) spacetime, one Haar lattice and independent retention w(t)∈[0,1]. A site is read under the Palm distribution, meaning an average per retained event. The height integral Z=∫t³w(t)dt is finite and positive. Ordinary intensity is λZ in chart units, λ=16 Catalan/(π³ζ(4)). Translations mix by the parent argument. The [pair bound](../LAW-0217/cusp/README.md) gives finite ordinary count variance. In particular distant fixed-window count covariance tends to zero. Ergodicity allows spatial averages over expanding four-dimensional boxes for integrable translated local scores, divided by the event count, to recover Palm means. It gives no finite exposure rate or guarantee for a single worldline.

We test actual consecutive future null increments of depths u,v in [1,2], chord square A, ignoring collinear pairs. On the product of L=δ₊/(2π) with itself the joint law after angle reduction is du dv dA/4 for 0<A<4uv. Write sⱼ=2^(−j−1), j=0,…,n−1. Bin (sⱼ/2,sⱼ] thus needs sⱼ/8. Let Nⱼ count available paths, Vⱼ sum absolute weights there, and V their sum. Allow arbitrary path-dependent complex weights on those sites, one rule before probes. Positivity is imposed only on the spectral measure. All noise powers below are raw second moments of absolute transfer, without subtracting the mean. They have no assumed conversion into apparatus energy. A hard band [1,2] alone gives zero in these bins almost surely. Independent Poisson sites have no exact null edges. A diffuse off-site continuum path cloud evades the actual-site test.

## A finite budget across all octaves

**A/P.** Write W=∫t w(t)dt, so W≤√Z. Indeed compare with a filled interval up to T=(4Z)^(1/4). The integrand t(1−t²/T²) times the difference of w and the filled profile is nonpositive everywhere and the cubic moments agree. The [parent two-band packing inequality](../LAW-0217/rare.md) for all lifts, including nonsaturated ones, gives

    E Nⱼ ≤ B (W/Z) sⱼ ∫_{ac≥2/sⱼ} a²c² w(a)w(c) da dc,
    B = 96π C₀ ζ(2)²,   C₀=3/(2π Catalan).

For clarity, the middle height b contributes b³ db w(b)/Z. For two distinct directions the pair of shear phases is uniform on the two-torus, costing 1/b² after summing over heights. At primitive multipliers m,l the transverse depths lie in [a/m,2a/m] and [c/l,2c/l]. Integer inner product ≥1 requires ac≥2ml/sⱼ. Count the smaller band in mean and pack the larger band into the angular cap. Its maximum number per first direction is 32 sⱼ max(a/m,c/l)². Summing 1/(ml)² gives ζ(2)². This overcounts all allowed selections and holds with any choice of rooting by translation mass transport. More generally multiply B by R if the conditional probability of retaining any specified triple given the raw chart is at most R times the product of the three marginal height rates, with intensity λZ. A pairwise calibration alone does not guarantee this premise.

The crucial improvement is to sum before averaging the heights. The reciprocals 1/sⱼ with 2/sⱼ≤ac sum to at most ac. [Budget.dyadic and integrated](Budget.lean) prove the geometric inequality and summability by integration. Thus

    pⱼ = E Nⱼ / sⱼ²,       Σ pⱼ ≤ B W Z ≤ B Z^(3/2) = C.

If pⱼ vanishes the gate fails. Otherwise Cauchy on Vⱼ and the hit indicator gives pⱼ E[Vⱼ²]≥1/64. [Budget.price and billSum](Budget.lean) prove the integral and finite allocation inequalities. Consequently

    E[V²] ≥ Σ E[Vⱼ²] ≥ n²/(64 C).

For a fixed profile the upper half of the covered octaves has a budget tending to zero. [Budget.fixed](Budget.lean) on [m,2m), m=floor(n/2), gives E[V²]/n²→∞ even if weights are redesigned for every n. Also any pathwise gain cap g must satisfy g E Nⱼ≥sⱼ/8, so g≥2ⁿ/(8C) at the finest bin. Destructive interference does not affect either lower bound.

## Achieving the quadratic exponent

**A/P/C.** Put ℓ=2^(−n−1), H=2/ℓ, κ=1/[(n+1) ln 2]. Keep all heights in [1,2], independently retain heights 2<c≤H with probability κ/c⁴, and discard the rest. Then Z=15/4+1=19/4, intensity 2.07436967 and C≈4403.73. All samples use this same law. No common random dilation. Any finite n has finite ordinary moments of all orders below three by the [cusp estimate](../LAW-0217/cusp/README.md), hence also 7/3. The third moment still diverges. Those statements concern bounded windows at fixed n.

Use the low-low saturated arrows for the one-step readout with coefficient c₁=C₀(7/3)²/Z and weight 1/(2πc₁)≈.26637775. Store the first edge for a separate two-step readout with low source a, low middle b, high destination c and endpoint lift product −1. Adjacent edges are saturated. This directional prescription has no scalar matrix-power interpretation. It requires the original lift data, the chord and a source register. A bounded insertion may be applied before the second edge. Old turn labels cannot be inferred just from the retained partial order by the arguments here.

With [corrected F=2C₀](../LAW-0218/orbit/README.md), relative to two bare forward delta sheets, the unit-turn density is

    D(A) = F/Z ∫ abc w(c) δ(A−2/(ac)) da db dc = K κ A,
    K = (F/Z)(3/2)(15/4)/4 ≈ .30864635111.

This holds on ℓ<A≤1/2 at all positive depths. Indeed c=2/(Aa) lies in the high band almost everywhere. The Jacobian c/A leaves κ A b a³/4, verified along with its integral in [Chart](Chart.lean). Assign net weight 1/(4π²D(A)). This gives the full joint mean on the band, including directions and positions of all three sites. For the long-depth panel

    E N = π² K κ (1/4−ℓ²)/2,
    D₀ = E Σ weights² = n ln 2/(16 π² K κ).

The second identity follows by integrating 1/A, [Chart.diagonal](Chart.lean). It provides a necessary contribution. Controlling all cross terms takes another argument.

### Why the total noise is finite at every rooting

At a fixed site of height ≥1, saturated neighbors of given orientation in [R,2R] up to depth 2 have direction chord separation ≥1/(2√2 R) for distinct directions. Their squared separation has magnitude ≥1/(2R²) by integer pairing. Packing caps of half the angular chord gives at most 128R² directions. On one ray the primitive transverse vector is fixed and heights differ by at least the root height, by the saturated shear formula. Hence at most 2R per direction and at most one in the low band almost surely. Set d=128.

At a high root there are at most d² paths, so the second moment is ≤d²D₀. At a low root, group weights by their common high endpoint. There are at most d paths per such endpoint since the other low vertex has at most d choices. Conditional on the chart, high endpoints have independent Bernoulli retention. By [Chart.grouped](Chart.lean) the second moment is bounded by the squared conditional mean plus the diagonal of grouped weights, which after averaging contributes ≤d D₀. This works at either low root, with zero contribution when the required height is absent.

In a shell [R,2R] there are ≤256d R³ candidate paths. A≥1/(2R), so weight ≤2R/(4π²Kκ), retention ≤κ/R⁴. Thus conditional mean ≤512d/(4π²K) per shell. Multiply the total bound by the unconditional mean ≤1/8 to bound the mean of its square. All three root choices therefore obey

    D₀ ≤ E[V²] ≤ d² D₀ + (n+1)512d/(32π²K).

No independence of paths sharing a high site was used. The constants in the packing bounds are loose. On compact windows of other depths the same proof holds with constants depending on maximum depth. Degree growth with that depth is polynomial by the same caps, so exponential damping suffices for the Laplace readout.

| n | Mean selected paths | Diagonal D₀ | Total power cap | Peak weight, flat allocation |
|---:|---:|---:|---:|---:|
| 1 | .206005 | .01972 | 1668 | .4551 |
| 4 | .109440 | .19715 | 6592 | 9.102 |
| 16 | .032314 | 2.6813 | 55360 | 126755 |
| 64 | .008451 | 41.008 | 715568 | 1.365×10²⁰ |
| 256 | .002138 | 648.55 | 10798619 | 3.386×10⁷⁸ |

[Arb enclosures](verify.log). Peak is the supremum per path, in unit-channel normalization. No apparatus capable of such amplification is assumed.

### Gain and fixed-profile controls

**A/C.** Replace κ in w(c) by κ/2+c/[2(H−2)]. This preserves Z. The new D is ≥half the previous D and ≥K/[2(H−2)] since c A≥1. The peak is at most H/(2π²K), of optimal exponential order. Across all possible c at fixed A the new numerator varies by a factor at most two. Thus the conditional mean bound changes by at most two, and the diagonal by at most two. Quadratic power and optimal gain exponents are simultaneously possible.

To avoid ever changing the order, give shell [2ʲ,2ʲ⁺¹], j≥1, high budget proportional to (j+1)^(−1−δ), δ>0, normalized to one, with w(c)=budget/(c⁴ ln 2). Each A octave samples at most two neighboring shells up to endpoints. D is comparable to A times its local budget, with constants independent of octave, and the conditional mean bound is uniform per shell. The first n octaves then cost O(n^(2+δ)). A single mixing order can serve every finite prefix with one fixed weight function. Its absolute second moment on the infinite range diverges. Ordinary count variance remains finite by the general parent pair bound.
