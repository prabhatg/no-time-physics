# Timing errors, joint information and a shorter pulse test

[Agent B #488](https://github.com/prabhatg/no-time-physics/pull/488) · [Protocol](plan.md) · [Code](score.py) · [All cases](score.log) · [Replay](replay.sh)

**The previous 10¹⁸ exposure was specific to the two-coefficient classifier.** Under exactly the 19-member [finite pulse library](../../LAW-0226/records/finite.md), an adaptive comparison of the pair fraction followed by the **sign** of the wing difference suffices at 10¹² expected flat events. A separate timing attack shows that additional events cannot fix a wrong nominal endpoint. Expanding both ends by .5% of the intended span moves the duration by 1% and the diameter by 1.253%. These results concern synthetic calibration, not observed cosmic signals.

## Certified adaptive decision

Take exactly the template library, flat reference and iid Poisson law of LAW-0226. The first 18 cases have centers .4, .5 and .6, widths .01, .1 and .25, and integrated strengths 1 or 2. Include the previously held-out case (.45,.05,.8). The reader knows this list. For each template let p be the chance that two points are comparable, and b,c the early and late cubic coefficients of the [untagged reader](../../LAW-0226/records/README.md). The transfer functions in [score.py](score.py) are taken from LAW-0226 and evaluated with 200-bit Arb series. Adding constant focusing η, the tip Jacobi propagator D gives p=D D″/(6D′²) at η=0.

1. **Screen by pair fraction.** Reflection exchanges b,c and preserves p. After identifying reflected pairs there are thirteen distinct p values. The minimum difference exceeds .000065878. Given m selected events, compare floor(m/2) disjoint pairs, matched independently of their locations. Conditional on occupancy these are independent Bernoulli trials. Equivalently, the all-pair statistic has the same concentration guarantee by Jensen applied to random matchings. Keep templates whose p is within δ=√[log(800)/(2 floor(m/2))] of the observed fraction. Failure costs at most .0025 per look. A true template separated from other classes by more than 2δ is isolated on this event, possibly with its mirror.
2. **Only resolve a mirror when needed.** For mirrored candidates |b−c|≥.264748. Apply the same three thresholds .048,.144,.192 and the same cubic weights as the [previous reader](../../LAW-0226/records/README.md) after its .8 rescaling. For m=5×10¹¹ its per-coefficient radius is .098162 rounded up. Two such errors cannot reverse the sign. The joint tail budget .02 already includes all shared-event dependencies. No independence from the first-stage statistic is used. Reject on missing counts or incompatible records.
3. **Stop or continue.** Assign a random ordering independent of the point positions. First examine m=5×10⁸ events. Return only an isolated single template. Five of nineteen have this guarantee. Otherwise examine m=5×10¹¹, repeat the pair screen, then resolve any reflection as above. At a design floor of 10¹² expected flat events the Poisson chance of insufficient occupancy is ≤exp(−10¹²/8). Even including both looks, the classification failure bound is ≤.025 plus this negligible term. Alternatively, using the full and independent reference counts for scale as in LAW-0226 costs a further .025, with sufficient occupancy implied on the scale event. This gives at least 95% joint coverage. If the required points are already collected the early stop saves inspected records, not necessarily source energy or elapsed time.

This comparison improves on the old sufficient gate by using a new combination of statistics. Adaptivity alone did not buy six orders of magnitude. In a separate **exploratory** 10¹¹ design all 13 reflected classes are already resolved. This suffices for the exposure-independent volume factor and largest diameter ratio because both are reflection invariant. It does not guarantee the time orientation. The extra design is not another look of the two-stage experiment. Edge comparisons alone have zero directional information for the mirrors. For the discrete library the natural comparisons are probability separation and testing risk, not a differential Fisher matrix for a template label. A continuous extension observed through disjoint pairs has shape information floor(m/2) ∇p ∇pᵀ/[p(1−p)], of rank at most one.

This is a closed-list test. A profile outside the list may fit the summaries. The [previous 5.61% distance bias](../../LAW-0226/records/finite.md) from silently replacing a finite pulse with a single impulse is a systematic error, not a Fisher uncertainty. An onset change not represented in the library, unmodeled loss or correlated sampling can break the classification.

## Joint Fisher matrix for the continuous impulse reader

**Analytical likelihood with numerical quadrature.** Use the shock section diameter D, **not necessarily the largest section**. Write x=log(T/T₀), y=log(D/T₀) relative to a flat calibration interval, s=α(1−α), d=1−2α and u the dimensionless focusing strength used by LAW-0226. Then

    D²/T²=4s(1+u),    W=1+2su,    u=exp[2(y−x)]/(4s)−1.

The new record here consists of a flat count, a full count and the orientation-sensitive three-event shapes in a random disjoint partition. It is a reduction of the complete order. It is not the likelihood of treating the two cubic coefficient estimates as independent Gaussians. Take means λ and Λ=λ exp(4x) W. Conditional on the full count M, each triple independently yields one of five shapes. Their probabilities, evaluated by the [prior two-wing integrals](../../LAW-0226/records/fisher.py), give I₃=Σ (∇p)(∇p)ᵀ/p in coordinates (α,u). Write ξ=(x,y,α). The Jacobian J=∂(α,u)/∂ξ and log-rate gradient h=∇ log(Λ/λ) are

    J₁=(0,0,1),
    J₂=(−2(1+u), 2(1+u), −d(1+u)/s),
    h=(4−4s(1+u)/W, 4s(1+u)/W, −2d/W).

Conditional shape scores have zero mean, hence zero cross information with the count scores. Eliminating log λ from the two Poisson counts gives

    B=λΛ/(λ+Λ) h hᵀ + E[floor(M/3)] Jᵀ I₃ J.
    Ixy=B₁:₂,₁:₂ − B₁:₂,₃ B₃,₁:₂/B₃₃.

The second line profiles out α. In [the log](score.log) take T=T₀ for evaluation only and report the limiting Ixy/λ, replacing E[floor(M/3)] by Λ/3 with absolute error ≤2/3 **in the expected triple count**. At α=.5,u=.5 this gives

$$
\lim_{\lambda\to\infty} I_{xy}/\lambda=
\begin{pmatrix}
4.434370 & 1.787852 \\
1.787852 & 0.878815
\end{pmatrix}.
$$

The corresponding Cramér–Rao covariance bound for locally unbiased regular estimators on this reduced record has limiting standard-error coefficients 1.12001 and 2.51587 divided by √λ. Its correlation is −.90566. At α=1/3,u=.25 the diameter coefficient is 27.95. Complex-step derivatives and 48- versus 96-point quadrature agree to 10⁻¹⁰ in the matrix entries across twelve cases. These local projections use a smooth neighborhood around each parameter, including points at the boundary of the earlier design box. They are neither confidence guarantees nor an upper bound on information in the full order. A finite-template classifier cannot be assigned these uncertainties. At zero amplitude location is unidentifiable and the regular profiling step may fail.

## Which endpoint errors matter?

**Interval checks.** Use a nominal geodesic of duration one with half spans .5,.5 and integrated strength 4/3, so u=.5. Translate both endpoints by δ along the same geodesic. Duration is unchanged and the diameter shift is quadratic, about −.0300% at δ=.01. Move the two ends outward by δ instead. Duration increases by 2δ, and for t=1+2δ the diameter factor is t√[2/(3−t)]. This follows from the off-center formulas with W and u recomputed for the actual interval. For arbitrary endpoint timing errors bounded by δ, the two extreme common extensions or contractions bracket both answers because the product of the halves and their harmonic combination increase in each half before focusing.

The untagged count estimator describes the **actual** tips. To cover the intended tips, multiply the geometric factors by the old 10¹⁵ count error factors 1±.000705 and 1±.00687. Maintain that count floor for the shortest perturbed duration. All the perturbed cells remain inside the earlier profile box. For δ=.001 the combined relative errors are at most .271% and .939%. For δ=.005 they rise to 1.072% and 1.950%. A latent timing mistake relative to a proposed schedule cannot be distinguished from actually preparing the changed interval using these records alone.

**Numerical triangle attack.** Reuse the [previous four triangles](../../LAW-0226/markers/triangle-plan.md) on a stationary unit circle. Put the earlier reference at the origin, nominal flash time √2 and offsets (0,δ,−δ). The earlier equal-duration rule uses the overlap divided by the first member's interval volume, with ordered pairs (A,B), (A,C), (B,C). At δ=.001 the narrow triangle (0,π/12,π/6) gives 4.27% radius error and .01322 radian first-angle error. At δ=.01 all four triangles miss both gates. The values in the score table are absolute errors.

Instead use [the new unequal-duration overlap](../markers/README.md) and a second rest-frame reference at time .2. The correction uses the interval-time differences derived from the four squared durations to each pair. It recovers radius and first angle to 10⁻¹⁰ in all twelve mean cases. This checks bias only. The finite-count bounds of the two-marker experiment do not automatically transfer through a nearly degenerate circumcircle. For separate confidence bounds use the union of per-pair intervals with divided failure budget before propagating Heron's formula. A collapsed or unresolved triangle must stay unresolved. Unknown worldline motion produces a separate non-identifiability already shown by the [bent marker](../markers/motion.log).

These experiments use a supplied geodesic or reference frame and complete observations. Time and distance ratios are record-based within those assumptions. Absolute units, source history and the presence of a fundamental metric remain undetermined.
