# Recovering spatial distance when the flashes are not simultaneous

[Design](plan.md) · [Calculation](check.py) · [Scores](check.log) · [Moving-marker protocol](motion-plan.md) · [Moving test](motion.py) · [Motion scores](motion.log) · [Replay](replay.sh)

The [LAW-0226 marker test](../../LAW-0226/markers/README.md) assumed simultaneous flashes on one circle. Remove both constraints. An overlap count still determines the **invariant spacelike interval** between the two emission events. Adding a second reference event separates the time offset from the spatial displacement in a chosen rest frame. Recovering the distance between moving objects at a common time needs further information. We give both a working reader and a counterexample.

All comparisons take place in the flat 3+1 incoming wing, with signature +−−−, c=1 and a common homogeneous Poisson density. The two reference tags P≺Q and all named flashes are supplied. The reader receives their order and interior counts only. We exclude fixed tags from Poisson counts. The evaluator supplies coordinates, not the reader. This does not estimate distance across the curved part of a pulse or the stress of an active detector. A fundamental metric with the same record statistics remains possible.

## What a single pair of flashes determines

**Analytical.** Assume Q precedes both A and B. First require A and B to be spacelike. Define U=PA², V=PB², X=QA², Y=QB², R=PQ² as positive squared durations and g²=−AB². A flat interval with squared duration U contains an expected ρπU²/24 events. Write H for the mean count shared by PA and PB in units of ρπ/24. Then one scalar z solves

    g² = (U−z)(V−z)/z,     0 < z < min(U,V),
    H = z² [1 + 2(U−z)(V−z)/(UV−z²)].

To derive this, transform to a frame in which P is the origin, A and B are at the same time T and their spatial coordinates are m+g/2 and m−g/2 on an axis. Such a frame exists by projecting PA perpendicular to AB to choose the time direction. Here m=(V−U)/(2g). Exchange labels if necessary to obtain m≥0. Partition the overlap by the bisector at m. The portion of PA on B's side is inside PB, and conversely on the other side. Integrate those two portions.

For explicit integration set T=1 temporarily by dividing all coordinates by T and write d=g/2. In the rest frame of PA the bisector cuts its spatial ball at fractional position c=m−(m+d)y in units of √U at time fraction y. The radius in these units is h=min(y,1−y). For −h≤c≤h the relative cap contribution is (h+c)²(2h−c)/4, and outside this range use zero or h³. The normalization integral of h³ is 1/32. For PB replace m by −m with d fixed. [SymPy](check.py) integrates the pieces, returning the combined volume factor (1+2d)[(1−d)²−m²]². Restoring units gives z=(T−g/2)²−m² and H=(1+g/T)z². Elimination gives the two displayed formulas. The equal-duration specialization reproduces the [previous cap law](../../LAW-0226/markers/README.md). A separate SciPy quadrature integrates the minimum of three transverse disk areas in the simultaneous frame and agrees within 2×10⁻⁶ absolute H units across the grid.

The partial derivative H_z is

    2z(U−z)(V−z)(3UV−z²)/(UV−z²)² > 0.

H rises from zero to min(U,V)². The squared gap decreases strictly since its derivative in z is 1−UV/z². At fixed z, H_U and H_V are nonnegative. Thus the inferred g² increases with U,V and decreases with H. The inversion works for unequal radii. If no shared event appears, there is no finite upper gap estimate from the plug-in value. If every point in the smaller interval is shared, the estimate reaches the null boundary. In both cases retain the uncertainty. A causal pair can instead be measured directly by its own interval.

## What the second reference fixes

Put P at the spatial origin and Q at the same position one reference duration later. Times in units of √R and spatial separations in the corresponding length units are

    t_A=(U+R−X)/(2R),     t_B=(V+R−Y)/(2R),
    Δt=(V−U+X−Y)/(2R),    L=√(g²/R+Δt²).

The common unknown rate cancels. Use the square roots of the five interval counts in place of U,V,X,Y,R and the shared count for H. Solving for the mixed event separation without Q cannot fix this rest frame. A different reference direction changes both Δt and L while leaving the invariant g unchanged.

In the test P,Q are separated by one time unit. In their rest frame A=(4,1,0), B=(4+δ,0,1), suppressing one coordinate. With δ=.1 the former equal-radius rule using PA as the sole denominator gives .87529 times the true spatial separation. Reversing the offset to −.1 gives 1.13260 times truth. These failures persist at unlimited density. The new inversion recovers every spacelike cell at the level of means. The causal case δ=1.5 is rejected by the spacelike reader. Neither method tells where B was at A's time without a motion model.

## Statistical and identifiability checks

**Analytical.** Conditional on n points in PA, the intersection count is binomial with probability p=H/U². For fixed U,V the conditional Fisher information in g is

    n [H_z · 2g/(1−UV/z²)]² / [U⁴p(1−p)].

[Scores](check.log) divide its expectation by the nominal PQ count in the chosen R=1 calibration. This conditional information assumes known radii. To bound full-order information without that assumption, independently and uniformly assign the Poisson events to six colors and use a different color for each of the six count regions. Under parameters (λ,U/R,V/R,X/R,Y/R,g/√R), write μ for their unthinned means, with λ the PQ mean. The split record has information Σᵢ(∇μᵢ)(∇μᵢ)ᵀ/(6μᵢ). The displayed inverse has nonsingular Jacobian in the regular interior, so this matrix has full rank. The complete incidence record contains at least this much information by randomized data processing. It is not the information matrix of the six correlated counts. Without constant shared density, deliberate thinning can change the common count relative to the marginals. Unknown complete metric scale also remains a nuisance.

**Concentration.** Let λ be a design lower bound on all six means, achieved at PQ here. All counts lie within relative error ε=√[3 log(240)/λ] of their means except with joint probability ≤.05 by the Poisson Chernoff bound and a union bound. Events are shared across intervals. No independence is used. In [the calculation](check.py) λ is set in the evaluator, not supplied to the estimator. Bound each unnormalized squared duration by multiplying its truth by √(1±ε) and H by 1±ε. Use opposite extremes of H and both durations for g², then divide by the appropriate R endpoint. Bound the signed time offset by the four corners of the numerator and denominator intervals. Propagate through the Euclidean norm with a zero lower bound on absolute offset if the interval includes zero.

| Expected PQ count | Simultaneous design bounds per cell |
|---|---|
| 10⁶ | No spacelike cell meets both tolerances. |
| 10⁹ | All nine meet .01 offset accuracy. The near-null ±1.4 cells miss 1% distance precision. |
| 10¹² | All nine pass both. Largest time error ≤.000074 reference durations and spatial relative error ≤.095%. |

These are sufficient guarantees at the specified inputs. The inverse is poorly conditioned near containment of the smaller diamond. Uncalibrated direction-dependent visibility, unknown density gradients or curvature in the reference panel invalidate the homogeneous law.

## Two flashes per moving object

**Follow-up.** Assume inertial trajectories between bracketing flashes A₀,A₁ and B₀,B₁. Infer the four tᵢ as above. In the test, the target instant is four PQ durations after P. Interpolate with weights u=(4−t_A₀)/(t_A₁−t_A₀) and v=(4−t_B₀)/(t_B₁−t_B₀). For all six flash pairs infer the spatial Lᵢⱼ. The two same-object pairs are timelike, so subtract their measured squared proper intervals from the squared coordinate time differences. For the four spacelike pairs use the overlap reader. With weights c=(1−u,u,v−1,−v), which sum to zero,

    L(4)² = − Σᵢ<ⱼ cᵢ cⱼ Lᵢⱼ².

This follows by expanding a squared Euclidean norm. No coordinate reconstruction, angular tag or synchronized flashes are needed. The [test](motion.py) uses unequal offsets on both worldlines. All 15 expected counts are at least λ/6, verified using **squared** duration variables squared again for the Poisson means. A draft incorrectly used the timelike squared duration as the relative mean. The final bound uses ε=√[18 log(600)/λ] for all counts simultaneously with failure probability ≤.05. At 10⁹ the sufficient error is 1.757%, at 10¹² it falls below .055%. A nonpositive lower bound is reported as open.

**Adversarial control.** Keep all four tagged flashes fixed. Replace the first marker's linear interpolation by two straight timelike legs meeting at x=1.1 instead of 1 at the target instant. The required velocities are .5 and −1/12. All observed intervals have the same law, while the actual equal-time separation rises by 5.119%. The unobserved bend has zero information in the stipulated record. It would require acceleration and an external support. The calculation treats the markers as kinematic test objects with no resolved gravitational or radiation signal. An extra flash at the desired instant or an independent acceleration bound would add information. Thus even perfect reference timing does not determine unrestricted worldlines.

Use `bash replay.sh` with the parent dependencies. The algebra and sign reductions are exact. Bisection and propagation use Arb intervals. The disk quadrature is an independent numerical diagnostic. No events were simulated for the concentration claims.
