# Can charge and binding fix gravitational strength?

**Certified counterexamples under analytic reductions.** On all nine spectral baselines, a smooth positive rival preserves eight exact readings, the threshold and the asymptotic tail while multiplying the total by **over 22**. There is no finite upper bound. Uniform absolute precision in the bubble on the whole spacelike axis is still insufficient. With a hard cutoff a separate example gives sharp bounds.

[Plan](plan.md) · [Eighth reading](extension.md) · [Resolution](resolution.md) · [Smooth test](smooth.md) · [Half-axis](uniform.md) · [Lean](Moment.lean) · [Replay](replay.sh)

## Scope

This independent mathematical audit received the positive Stieltjes proposal and [prior count](../../LAW-0200/common/README.md). For x=Q²/4 and u≥1 let

    F(x)=16π²B(4x)=∫ρ(du)/(u+x),   Z=2B,   M=∫ρ(du).

Fix the copy count and keep the matched vacuum assumption. Under the minimal common heat relation in the [kernel study](../kernel/README.md), 1/G scales with M. The constant limit of 1/[N Q² Z(Q²)] is 2π²/(N M) for N copies. We test identification of this cutoff-sensitive moment using long-wave combined channels. The rival has an unknown UV shape. No guarantee of a microscopic determinant or of separate-current and stress positivity follows.

The seven x values are 0, 1/4, 1, −9/16, −39601/40000, 1/64 and 1/16. These include two electric readings, both alternative neutral rest inputs and the mixed transfers. Keeping the rest contacts gives the same subthreshold poles by monotonicity. Their residues can change. Both laws can use the same supplied metric. Momentum, duration, lengths and trial closure are inputs.

## Smooth alternatives at the actual calibrations

Add x=64 and let D(v) be the product of v+x over these eight x. Put

    z=(1, 3/2, 2, 3, 4, 6, 8, 16).

For every T≥32 and 1/8<h<1/4 modify the density at the nine disjoint arguments zᵢ+h and T+h respectively by the following amounts times g(h)/(32768 T⁷),

    −D(zᵢ+h) ∏_{j≠i} (T−zⱼ)/(zᵢ−zⱼ),    D(T+h).

For r=8h−1 let g=exp[4−1/(r(1−r))], zero outside. It is smooth, at most one and integrates above 1/48 by taking the middle third where g≥exp(−1/2)>1/2. D(v)/(v+x) is degree seven at each measured x. The signed reading change vanishes by interpolation at T+h. The mass change before multiplication is ∏(T−zⱼ), the monic degree-eight remainder. [Symbolic checks and Z3](smooth.py) verify these identities and signs.

For ρ=√(1−1/u)[1+(u−1)/L²]^(−p), L=8,16,64 and p=5/4,3/2,2, the density on all eight lower intervals exceeds 1/5. The eight changes have magnitude below 2267/32768 by bounding D at h=1/4 and every (T−zⱼ)/T by one. The high bump is positive. The larger amplitude 1/1000 fails at the center. The initial M≤L²/(p−1)≤16384. For T≥128, ∏(1−zⱼ/T)>1/2, so the increase exceeds T/(48·65536), exceeding 349525 at T=2⁴⁰. The densities agree below 9/8 and above T+1/4. There is no uniform scale for onset of the tail.

For arbitrary x≥0 the change in F per unit added mass at shift h is

    D(−x) / [(T+h+x) ∏ᵢ(zᵢ+h+x)].

[Exact check](uniform.py) clears denominators and tests nine distinct values of each T,h,x. Degree at most eight in each variable gives the identity. The first seven paired factors have magnitude ≤1 and the last ≤4. Reduce the entire perturbation by 1/√T. Then ΔM still grows at least as √T/(48·65536), while sup |ΔF| ≤ 4ΔM/T ≤ 4/√T. Exact F on the full axis identifies M via xF(x)→M. Uniform absolute precision in F differs from relative precision in xF(x). On [1,16], x≥1600 ensures xF(x)>.99M. [Lean](Moment.lean) proves cleared inequalities, products and finite aggregation. Interpolation, limits and integration are analytic reductions.

## Sharp cutoff controls

**Certified for separate rational inputs.** On [1,16] let D₇ use the first seven arguments. Put weights D₇(zᵢ)/|∏_{j≠i}(zᵢ−zⱼ)| alternately into A and B, starting with A. [Independent checker](verify.py) tests [weights](spectra.csv), [probes](probes.csv) and dual identities. These atomic controls need not have a two-charge continuum.

Each integral of a polynomial of degree ≤6 against ρ/D₇ is known from partial fractions. Subtract from D₇ either of the following monic polynomials,

    (u−1)(u−2)²(u−4)²(u−8)²,    (u−16)(u−3/2)²(u−3)²(u−6)².

The signs are opposite throughout the band. A and B attain equality respectively. The sharp interval for M is approximately [33.115896,34.115896]. Its ratio 1.030197 excludes a common 1% estimate. The same two laws extremize every further F(x) for x>1. For each polynomial P use [D₇(u)−P(u)D₇(−x)/P(−x)]/(u+x), of degree six with residual of known sign.

Take C=(A+B)/2. At its exact eighth reading x=64 the bounds tighten to [33.576714,33.628541] rounded, ratio 1.001544. For μ=C/D the monic fourth orthogonal polynomial P₄ gives the lower dual D−P₄². For the upper dual use D+(u−1)(16−u)P₃² with P₃ monic orthogonal for (u−1)(16−u)μ. Both are of degree ≤7. The checker verifies root counts. For any interior mixture of A and B the roots are simple and interior, since otherwise multiplying by factors at interior sign changes contradicts orthogonality. Interpolation at the four roots or at the three roots and endpoints integrates degree seven exactly. Division by the nodal polynomial leaves a quotient killed by orthogonality. Node weights are positive by integrating squared cardinal polynomials. In the five-node case divide each square by one nonnegative endpoint factor vanishing away from its own node and normalize at that node to stay at degree seven. Multiplying quadrature weights by D at these nodes gives attaining positive measures.

Both dual slopes on the eighth reading are positive by evaluating the numerator at −64 and dividing by D₇(−64). The worst lower and upper values occur at opposite ends of the uncertain interval, intersected with the feasible interval. Mixtures span that interval. [Exact binary search](resolution.py) gives the largest passing relative half-width on a 10⁻⁸ grid around C. It is **.260150%** for upper/lower ≤1.01 and **.581406%** for one estimate within 1% of all possibilities. At ±1% even the original extremes survive. Without the cutoff [tail controls](tail.csv) add T/512 at T while preserving eight readings of C. T/4 gave negative weights at T=32 and was rejected. An initial reversed Z3 interval condition was corrected to u≥9/8.

## Detector cost

**Certified conditional on the meter.** Assume independent binary records with click probability F(x)/F(0), no erasures and equal priors for A and B. For affinity H=√(pq)+√((1−p)(1−q)), optimal risk lies between (1−√(1−H²ⁿ))/2 and Hⁿ/2 by Cauchy and the geometric mean bound. [Arb](meter.py) shows that the best among Q²=9,16,64,256 is 256. Exactly **350264 preparations** suffice and are necessary for 5% risk there. The likelihood ratio increases with count. The checker brackets the threshold and sums binomial tails at consecutive sample sizes, bounding omitted terms geometrically. Risk cannot increase since a record can be ignored. Other probes require at least 629799 launches. [Meter log](meter.log) reports risks in 10⁻¹³ ticks. This is a pairwise cost. A third law can still pass every reading. Other scaled logs use 10⁻⁸ ticks rounded down.
