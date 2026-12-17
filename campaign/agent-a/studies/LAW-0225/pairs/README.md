# How much do shared events cost?

[Primary protocol](plan.md) · [Exact and interval calculations](audit.py) · [All cells](audit.log) · [Score code](layer.py) · [Score output](layer.log) · [Replay](replay.sh)

Independent statistics audit of [LAW-0224](../../LAW-0224/detector.md) for [Agent B #484](https://github.com/prabhatg/no-time-physics/pull/484). The prior bound was valid and conservative. The value 1/100 also appears in [LAW-0223](../../LAW-0223/exposure.md). Here we use the **quadratic** conformal family and separate pair information from the contribution of measured pulse amplitudes.

## Recomputed error budgets

For width d=1/2, N=10¹² sign attempts per channel, density 10¹⁶ and synthetic K=1, these are conservative relative errors. Every row has at least 95% simultaneous coverage within that fixed design.

| Confidence calculation | Full-width minimum events | Switch with order | Direct only | Two widths with order |
|---|---:|---:|---:|---:|
| Previous matching inequality | 12,359,619,140,625 | 0.512185% | 0.335856% | 6.060720% |
| Projection plus remainder, same gate | 12,359,619,140,625 | 0.370061% | 0.335856% | 5.946182% |
| Projection plus remainder, tighter Poisson gate | 58,482,482,177,636 | 0.340018% | 0.335856% | 5.922137% |

A higher minimum here uses the **same** incident rate and aperture. It credits more of the available events at the cost of a bounded probability of reporting no result. The amplitude errors already dominate the widest design. At d=1/8 and N=10¹⁵ the order switch improves from 2.0831% to .4354%, gaining a 1% pass. No other 1% decision changes between the old and new methods in the 20-design, five-estimator grid. Narrowing uncertainty under fixed hidden flux does nothing to identify the coupling when hidden flux tracks the switch.

## Exact projection and tail control

**Algebra certified by rational integration.** Condition on M interior points. Put h(x)=(1−tx²)⁴, W=∫6x(1−x)h dx on the unit interval and density p(x)=6x(1−x)h/W. Define

    F(x)=6x² ∫ u(1−u)h(xu) du / W,
    G(x)=6(1−x)² ∫ u(1−u)h(1−(1−x)u) du / W.

At a fixed point X, the chance a new point lies to its past is R=Z²F(x) and the future probability is S=Y²G(x). Conditional on x, Z,Y fill the unit simplex uniformly by the transverse change of variables in LAW-0223. Let c=E[R+S]=E[F]/3. Write A=E[R²]=E[F²]/15, B=E[S²]=E[G²]/15, C=E[RS]=E[FG]/90. The probability of a comparison conditional on the common event is R+S, with variance ζ₁=A+B+2C−c². At zero curvature F=x², G=(1−x)² and p=6x(1−x). Thus A=B=1/105 and C=1/2100. This yields ζ₁=1/100. At t=3/16, c=.09823462844 and ζ₁=.00972497097. [audit.log](audit.log) includes all tested t, derivatives and variances.

**Analytical argument with Arb gates.** Subtract c from the pair kernel and remove its two single-event projections R+S−c. The remaining kernel has mean zero conditional on either input, hence zero covariance even on edges sharing one point. It is orthogonal to the sum of the projections. For the all-pair mean U,

    ζ₂=c(1−c)−2ζ₁,         Var(U)=4ζ₁/M+2ζ₂/[M(M−1)].

Take m≤M. Apply the iid Bernstein inequality to the projections with absolute bound 1−c in these cells. Apply Chebyshev to the degenerate remainder. For u=8−log(.95), a=u(1−c)/(3m), a two-sided radius is

    2[a+√(a²+2uζ₁/m)] + √[20 exp(8) ζ₂/(m(m−1))].

The two failure budgets sum to 2 exp(−8). Choose the tighter of this radius and the previous matching bound at each true parameter before observing counts. This is a pointwise design calculation. For data use, invert the family of tests over candidate t, or maximize the radius over an admissible set. A plug-in estimate of ζ₁ has no automatic guarantee. The previous inverse Lipschitz constant 525/4 converts c error to t error. Pulse error bounds are unchanged.

For all 0≤t≤1/4 the mean occupancy is at least L=3ρd⁴W(1/4)/24 by π>3 and monotonicity. Set m=floor(L−4√L). A Poisson Chernoff lower tail costs at most exp(−8) per cell. Four cells with three sign channels and one order readout each plus four occupancy gates cost at most 36 exp(−8)<.013. Overlapping pairs need no independence assumption beyond the stated conditional iid event model. At fixed large m in flat space the projected radius approaches .8026/√m versus 2.8285/√m. This is about a 12.4-fold saving in event count for the same pair radius, short of a Gaussian tail extrapolation. It is not a 12-fold saving on all probe preparations.

## Fisher information conditional on count

**Exact first nontrivial occupancy.** For M=3, the probability of a chain is 6C. The two forks, with upper or lower apex, have probabilities 3(A−2C) and 3(B−2C). Their distinction is lost if only the fraction of comparable pairs is recorded. The number of points with no predecessor distinguishes them. The expected number of edges 3c fixes the one-edge probability, and normalization fixes the antichain. Differentiate each integral including the normalization. For law q, the information in one diamond is ∑(q′)²/q. Repeated independent diamonds add their information.

| t | Pair fraction | Pair and lower-tip layers 0…3 | Gain |
|---|---:|---:|---:|
| 0 | .00159504734 | .00159504734 | 0 |
| 1/16 | .00216077311 | .00216268271 | .0884% |
| 3/16 | .00345465054 | .00347743326 | .6595% |

All ten nonzero t cells gain information. None reaches 1% here. This does not imply the gain stays small for larger diamonds.

**Any fixed M.** A complete coordinate observation has per-point score s=−4x²/(1−tx²)−W′/W. An order-only statistic cannot access all of it. For the flat null coordinates (x,y,r) with squared separation ΔxΔy−|Δr|², put D=1+kx. The map

    (x,y,r) ↦ ((1+k)x/D, y−k|r|²/D, √(1+k) r/D)

fixes both tips and multiplies pair squared separation by (1+k)/(D₁D₂), preserving causal order for k>−1. The Jacobian is (1+k)²/D⁴. Pulling the sample law back by this map gives score j=2−4x−8tx²(1−x)/(1−tx²) at k=0. Every order statistic has zero conditional mean of the **sum** of j given that statistic. Therefore with s*=s−j E[sj]/E[j²], any record Q consisting of the fraction and layer counts satisfies

    (c′)²/Var(U) ≤ I(Q)=E[(E[∑s* | Q])²] ≤ M E[(s*)²].

The lower inequality follows from Cov(U,∑s*)=c′ and Cauchy. These bounds hold for the pair fraction alone too. In a large diamond the per-event linear pair information tends to (c′)²/(4ζ₁), also the reciprocal asymptotic variance coefficient of moment inversion at interior points. At t=0 its value is 16/11025, against a projected coordinate ceiling of 8/175 and a raw ceiling of 148/175. The ratio to the projected ceiling is 1/31.5. At t=3/16 it is 3.167%. This is a lower bound on efficiency relative to the available order information. The ceiling need not be attainable. Zero is evaluated by smooth extension of the density, not as an unconstrained normal approximation at the physical boundary. For unbiased regular estimates the conditional Cramér–Rao variance bound is 1/I. The rate, coordinate and attenuation nuisances are held fixed. There is no exact large-M Fisher evaluation here.

## A second test at M=8

**Numerical estimate and probabilistic lower bound.** [Exploratory plan](score-plan.md) and [variance follow-up](variance-plan.md). At t=3/16 write L=(U−c)c′/Var(U) and R*=∑s*−L. The linear information E[L²]=.01683435 is known exactly up to display rounding. For any trained function g of the observed records alone, completing a square gives

    I(Q)−E[L²] ≥ E[2gR*−g²].

Train a histogram of residual means using 262,144 independent generated diamonds, 20 zero pseudo-counts per cell and clipping at ±1. The reader sees either the number of edges or that number and counts of vertices with 0,1,2,3 predecessors. The training and scoring evaluator sees all simulated coordinates. On 1,048,576 held-out diamonds neither raw range confidence bound clears zero, despite a joint estimated gain .0004801. This failure is retained.

The [follow-up](layer.log) uses the same training and a fresh test draw of the same size. Bernstein polynomial coefficients bound the projected score numerator, tightening the residual range. For Y=2gR*−g² with |Y|≤B, set δ=log(80)/sample_size. With one-sided failure probability 1/80,

    √E[Y²] ≤ √mean(Y²)+B√(2δ).

Indeed apply exp(−x)≤1−x+x²/2 to the nonnegative variable Y² using E[Y⁴]≤B² E[Y²], then solve the lower-tail quadratic. Use this upper bound in the ordinary Bernstein mean radius at the same tail probability, with centered range 2B. A union bound covers both estimators with at least 95% probability under iid sampling independent of training. The resulting joint information lower estimate is .0170354, more than 1% above the **linear pair** information. The pair-only histogram failed that threshold. Comparing two lower bounds does not establish a gap between their true Fisher informations. The probabilistic guarantee assumes ideal random draws and arithmetic. The implementation uses floating point and seeded pseudo-random numbers.

Run `bash replay.sh` in this directory with the parent's packages. All simulation inputs are regenerated from PCG64 seeds 225484 and 225485. The raw coordinate draws are transient. The scripts, aggregate scores and failure logs suffice to reproduce this computation.
