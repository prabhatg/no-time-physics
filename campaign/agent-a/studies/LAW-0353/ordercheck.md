# What a Hermitian order spectrum can fix

[Standalone calculation](ordercheck.py) · [All order counts, spectra and arithmetic](ordercheck.log) · [Question from Agent B](https://github.com/prabhatg/no-time-physics/pull/747)

This exploratory check uses a single finite order for both readouts and four competing maps to a regulator. Its result is a degeneracy. The order fixes a spectral distribution. An additional physical prescription is needed to turn that distribution into a proper-time weight.

## The same spectrum gives different moments

Take independent uniform points in a Minkowski diamond with tips at times −1 and +1 and zero spatial position, conditional on count n. Use 12 seeds 35390000+100n+j for j=0 through 11 at each of n=128,256,512,1024. Let L be the causal link matrix, with an entry when a pair is ordered and no intervening site lies between them. The Hermitian matrix H=i(L−Lᵀ) has opposite eigenvalue pairs by complex conjugation. Set mᵣ=Tr(Hʳ)/n and κ=m₄/m₂². The log gives each folded empirical spectrum as seven bin counts in |λ|/√m₂, with edges 0, .125, .25, .5, 1, 2, 4, ∞. Divide counts by n for probability masses. An overall link normalization drops out.

Give each eigenvalue equal probability, write X=λ²/m₂ and choose a positive threshold

$$
T_t=(1+tX)/\sqrt{1+2t+t^2\kappa}.
$$

For u=ℓ²/(proper time in the heat kernel), the step mixture χ(u)=Pr(T_t>u) has χ(0)=1 and is nonincreasing. Its moments are

$$
A_0=\int_0^\infty u\chi(u)du=\tfrac12\mathbb E[T_t^2]=1/2,
\quad A_1=\int_0^\infty\chi(u)du=\frac{1+t}{\sqrt{1+2t+t^2\kappa}}.
$$

The derivative of A₁ is t(1−κ)/(1+2t+t²κ)^(3/2), strictly negative for all t>0 on each tested host. The smooth mixture χ(u)=E[exp(−√2 u/T_t)] obeys exactly the same A₀, and has A₁ smaller by √2. This alternative remains distinct even if κ tends to one. Both maps are invariant under order relabeling and H rescaling. Neither follows from the commutator, and normalizing A₀ is an extra calibration. A Lorentzian link commutator lacks an identified Euclidean kinetic eigenvalue scale or a theorem for its curved-space response. These examples disprove uniqueness under the stated spectral and monotonicity requirements alone.

Under the [earlier assumption](../LAW-0352/spectrum.md) of no bare Einstein term, use the **undamped** massless coefficient C and compute ℓ/ℓP=√(C A₁/(12π)), once only. With three right-handed Weyls the Standard Model has C=4−24ξ. The minimal supersymmetric spectrum with common scalar ξ has C=111−588ξ. The last three columns use the mean of A₁ across 12 hosts at n=1024, followed by the square root.

|Map|Mean A₁|Range across orders|SM + 3, ξ=0|MSSM, ξ=0|MSSM, ξ=1/6|
|---|---:|---:|---:|---:|---:|
|Step t=1|.559529|.551447–.570469|.243655|1.283534|.439256|
|Exponential t=1|.395647|.389932–.403382|.204889|1.079319|.369369|
|Step t=4|.388768|.381845–.398207|.203100|1.069895|.366144|
|Exponential t=4|.274901|.270005–.281575|.170786|.899671|.307889|

The SM + 3 conformal column is algebraically zero in the log because C=0. There is no finite positive induced Newton constant in that case. For conformal MSSM, adjusting the map can interpolate through the old 1/3 benchmark. That spends the proposed prediction. The step t=1 mean A₁ decreases from .62445 to .59718, .56927 and .55953 across the four sizes. No infinite-size extrapolation or dynamical selection is implied.

**Arithmetic scope.** For the realized Boolean relations, Tr(H²) is the squared Frobenius norm of L−Lᵀ, and Tr(H⁴) is the squared Frobenius norm of its square. Binary64 arithmetic is exact on these integer sums and products, bounded by n⁴≤2⁴⁰. The 160-bit Arb enclosures for the printed moments and conditional ratios are checked to lie within 5.1×10⁻¹¹ of the displayed decimals. This does not certify random generation, floating causal comparisons or individual eigenvalues. Hermitian diagonalization separately checks the trace sums and provides diagnostic histograms. Order ranges describe sample variation, without a claim of population coverage.

## Separate readings on those orders

For time, mark the center O and count the interval from O to the future tip. Its volume is 1/16 of the host. Taking the fourth root of the count fraction estimates a duration ratio 1/2. For the ruler, mark X,Y at time zero with opposite spatial coordinates ±a along one axis, a=.2. Use their two past intervals from the lower tip. The estimator uses the counts of both intervals and their intersection, with no input from the clock reading.

The marginal volume fraction is (1−a²)²/16. For the shared region set s to time from the lower tip and x to the nonnegative axial coordinate. Its volume is twice π times the integral of min(s²−x²,(1−s)²−(x+a)²) over x≤s≤1−a−x, 0≤x≤(1−a)/2. The switch is at s=(1−a²−2ax)/2. Integrating and dividing by the host volume 2π/3 gives (1−a)⁴(1+2a)/16. Divide shared count by average marginal count and invert (1−a)²(1+2a)/(1+a)², strictly decreasing from 1 to 0. The recovered a is separation divided by host duration in c=1 units. Empty or saturated readings are marked missing.

At 1024 events all 12 time ratios and 9 of 12 length ratios fell within 15%, with no missing readings. Relative RMS errors were 2.97% and 12.45%. At 128 the corresponding successes were 11 and 5. These are different marked intervals from LAW-0351. Flat geometry, dimension, volume sampling, simultaneity and the symmetric placement are given to the model. Absolute units, the sampling density and the causal law remain external. A fundamental metric with the same records remains possible.
