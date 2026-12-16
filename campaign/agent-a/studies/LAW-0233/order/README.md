# Can a left-hand observer see all three cones?

[Protocol](plan.md) · [Computation](cones.py) · [Output](cones.log) · [Parent event](../../LAW-0232/nonlinear.md)

**A difference of characteristic speeds need not be an observable pulse separation.** The left sector can count the ideal lag of the slower right cone. It lacks a demonstrated way to excite and select that pulse. The faster hub arrival is too close for the direct lag clock at the specified density.

## Paths and clocks

Use the parent's μ units throughout this module, s=13.1779289617 μ². Convert a number k here to the main study's mass units by dividing by √s. Reconstruct y, N at B=1 from y_L=1, y_R=1.003 and the implicit radiation equations. The ratio of characteristic coordinate speeds to left light speed is

    L   1      hub   1.00000062236      R   .988142913

The emitter and detector are comoving in L, aligned along one axis and separated by comoving d. Their proper separation at emission is d. Launch a single localized tensor disturbance and left light from the same event. An L observer must autonomously retain candidate earlier records, wait for the light and later disturbance, identify their association with the launch and compare them after causal collection. No remote timestamps are available. Ideal identity marks, complete local marks, a stable trigger and negligible detector delays are explicit resources. Missing or unidentifiable modes give unresolved runs.

In L conformal time u measured from emission, write cᵢ=Nᵢ/yᵢ, c_C=1. Integrate

    d ln B/du = B √(sx/3)/c_L,    dτ_L/du = B y_L,
    dχᵢ/du = cᵢ/c_L.

Use the parent y derivatives per ln B, solve each χᵢ=d and compare detector proper times with u=d. These are characteristic paths in the given metric background, not packet centroids. Two integration step ceilings agree to better than 10⁻⁶ relative in the reported lags. The L apparatus registers only the sign from arrival order and the causal interval count between recorded arrivals. The mark intensity is uniform per L proper four-volume. For a time interval [u₁,u₂] the exact volume here is

    (4π/3) ∫ (B y_L)⁴ min(u−u₁,u₂−u)³ du.

Read its fourth root relative to a prior count at the same observer, multiplying by the sign. The evaluator uses a prior duration d for the reference and tunes the reference expectation to 10¹² separately for each design. No launch or stop uses a predicted lag. Equality of nominal length and reference duration is a choice for the synthetic targets. Inferring a speed requires independently reading the arm and the evolution during flight. The density and reference scale are external.

| d | mode | proper lag/d | expected lag marks | sufficient reference mean |
|---|---|---:|---:|---:|
| .1 | hub | −6.1664×10⁻⁷ | 1.45×10⁻¹³ | 5.53×10²⁷ |
| .1 | R | .0119770 | 20577 | 3.89×10¹⁰ |
| 1 | hub | −5.6782×10⁻⁷ | 1.04×10⁻¹³ | 7.69×10²⁷ |
| 1 | R | .0117806 | 19260 | 4.15×10¹⁰ |

The last column uses multiplicative Poisson Chernoff bounds and a union over two counts for one comparison. Requiring at least 3 ln(400)/.15² expected events in each gives 99% coverage at ±15% in both counts, hence a factor between .927 and 1.079 on the fourth-root ratio. Mean volume corrections are under .001 relative here. An ideal arrival order could mark an advance even when the count is zero. The zero count itself supplies no precision on the delay. A pre-established phase comparator would have a different resource budget.

## Independent distance

Use a common tip at u=−√5 d/2 and two simultaneous emission-slice endpoints at ±d/2. This requires labeled endpoints and the specified slice. Compute the proper volume A of one arm and I of the overlap. Each slice at u=−t intersects a ball of radius √5 d/2−t with a ball of radius t centered at the endpoint. For the overlap intersect both endpoint balls and integrate disks transverse to the baseline. Both integrals use the L volume weight (B y_L)⁴. Records are compared only when the endpoint data have been delivered to a common future. No propagation time of the test wave enters the ruler.

Apply the [parent flat inversion](../../LAW-0231/order/README.md) to the recorded counts. With reference count J, the inferred ratio is (A/J)^(1/4) h⁻¹(I/A). In flat geometry h(z)=q²(3−q)/(1+q) with q=((√(z²+4)−z)/2)². The flat control recovers one within 10⁻¹⁰ at mean volume. The expanding geometry gives 1.00000056 at d=.1 and 1.00005675 at d=1. Both pass the 1% mean test, but the latter exceeds the parent .000019 flat arm tolerance. At d=1, treating the cone as frozen would also predict a hub advance about 9.6% too large.

Drift in density by 1/16 during a lag halves its inferred duration relative to an undisturbed reference. Multiplying all proper lengths and durations by two and reducing density by 16 preserves every order count if the dimensionful generator parameters transform consistently. The prior [overlap counterexample](../../LAW-0232/order/README.md) can mimic a change of distance too. An unmeasured trigger offset of .012 exactly reproduces a delayed time of 1.012 on a luminal leg at unit range. Z3 checks these idealized ambiguities and fixed-density and latency controls. A fundamental metric giving the same joint records is always allowed.

## Tensor access and cost

At the event freeze the transverse traceless system in hub time. In order L,C,R use W=diag(p y_L³/N_L,r,p y_R³/N_R), incidence rows (1,−1,0),(0,−1,1), and

    Ω² = k² diag(cᵢ²) + W^(-1/2) Eᵀ diag(ps Nᵢ yᵢ²) E W^(-1/2).

The link term follows by expanding the spatial square-root trace to quadratic order in the relative traceless strain. Differentiate eigenvalues to obtain group speeds k Σⱼ cⱼ² vⱼ²/ω for normalized canonical eigenvector v. Divide by c_L for readings in the L frame. This neglects cosmological friction and time-dependent mixing. At large k the mode tending to R has tiny projection on a local L kick. The L-to-L resolvent residue in canonical units is v_L². For a deliberately optimistic conditional experiment, stipulate independent normalized one-quantum L preparations, perfect projection on the normal-mode basis, and success probability v_L². This projection is stronger access than an L-only detector normally has. For an actual classical drive the spectrum and the detector response are needed too.

At k=425 μ, the R-like group speed is .988107 of L and the selection probability is 6.99×10⁻¹⁵. The idealized 90% chance of at least one selection takes 3.30×10¹⁴ attempts. Multiplying the selected branch quantum energy by the attempt count gives G times cumulative energy about 1.38×10⁵ in μ units at Gμ²=10⁻¹². This is a characteristic throughput estimate, not simultaneous stored mass or a lower bound on all protocols. Sending that much energy together through a unit region would invalidate weak backreaction. Sequential preparation takes time and changes the background. The hub-like branch at the same k has much larger projection but k times its unit-range group advance is only .000126. A pulse with bandwidth at most k cannot resolve that lag by width alone. Neither a phase-sensitive comparison nor the energy needed to distribute and retain all marks is derived here. The 425 μ scale is a [conditional scattering ceiling](../../LAW-0231/cutoff/README.md), not a guaranteed frequency range. The higher k rows are formal probes.

The propagation test therefore has three independent limitations. The order reader needs a density law and arm calibration. Measured speeds require signal identification and latency control. Physical mode access becomes expensive precisely where the principal cone limit separates cleanly.
