# Reading a shared scale from one finite survey

[Plan](plan.md) · [Causal extension](past.md) · [Lean](Reader.lean) · [Arb and Z3](verify.py) · [Results](verify.log) · [Replay](replay.sh)

**Scope.** This answers the finite reader question in [Agent B #473](https://github.com/prabhatg/no-time-physics/pull/473) for the [LAW-0218 scale mixture](../../LAW-0218/mixture.md). The scale can be estimated from a single sufficiently large causal count window, subject to supplied volume, a known rate law and monitored efficiency. The transmitter can even eliminate the scale label entirely from its two-step output if it knows the chord, saturation and unit-turn tags. The large survey below tests inference separately. Neither conclusion closes the fixed-scale support gap.

## Relative variance of one finite cube

**A with a Lean variation estimate.** Write λ₀≈1.63766 for the hard-chart intensity and c_raw≈1.035638 for its raw forward sheet. In a frame fixed externally, use a four-dimensional cube of side L. At scale r the unthinned side is T=L/r and independent survival is h=min(r,1). The observed count N has mean λ₀hT⁴. Its squared coefficient of variation is bounded by

    v(T,h) = 1/(λ₀ h T⁴) + [2π√3 c_raw + 8π√3 (196/135) d(T)]/(λ₀ T²),
    d(T) = ζ(3)[3+log(1+6T²)].

To derive this, let J(s) be the unit-cube pair overlap against δ(x²−s) in the difference x. The raw null term includes both orientations. The spatial integral at each time t has radial Jacobian ρ/2, ρ=√max(0,t²−s), and the overlap factor is (1−|t|)₊ times the product of (1−ρ|nᵢ|)₊ in spatial direction n. The support is −3≤s≤1. Clip ρ at √3 without changing this formula. Thus sup J≤2π√3, and its total variation is at most 4π√3, by monotonicity of the clipped radius and the opposite monotonicity of the product. [Reader.variation](Reader.lean) gives the increment estimate. Integrate over directions and time, using ∫(1−|t|)₊dt=1.

For non-null partners use [the exact parent sheet expansion](../../LAW-0217/intensity.md). For each sign the sheet sum before the factor c²/b at heights b,c in [1,2] is

    Σ_{m≥1} Pₘ J(±2m/(bcT²)).

The discrepancy |Σ_{1≤m≤X}Pₘ−P̄X| is at most d(T) throughout 0≤X≤6T². Indeed the divisor expansion bounds it by Σ_l l⁻³ Σ_q q⁻¹ min(1,X/(lq)). The inner sum is at most 3+log(1+X) by the harmonic estimate up to floor(X/l) and the inverse-square tail beyond, also for X/l<1. Partial summation on each sign now bounds the difference from the continuous integral with coefficient P̄ by 4π√3 d(T). Together the two continuous integrals give P̄ bc T²/2 since ∫J=1. Averaging c²/b against the hard site law and dc gives 196/135 for the error and leaves λ₀T² for the continuous term. The unscaled cube pair integrals supply T⁶. After independent thinning, division by the squared mean and adding the diagonal gives v. This finite-volume control uses no independence between distant cubes.

## Typical site and causal survey

**P/A.** For a survey count normalized by its conditional mean, y, let bad mean |y−1|≥δ, δ=.01. If launch sites are taken from that survey cube, their sampling biases the probability by y. [Reader.bad and biased](Reader.lean) give an upper bound of (1+δ)v/δ². A zero count never produces a launch in this retrospective version.

For an operational version, use a separate equal-sized survey cube translated four side lengths into the past of the launch cube. Its entire contents are timelike earlier than every launch. Supply a uniformly random grid offset independent of the sites. At a typical site this implements the size bias by the launch cube's normalized count x, by integration over launch positions and stationarity. [Reader.causal](Reader.lean) proves pointwise

    δ² x 1_bad ≤ (1+δ/2)(y−1)² + (δ/2)(x−1)².

Taking expectations gives the same bound even if the two counts are correlated. A zero survey count is a failed estimate. No finite-speed broadcast hardware or processing model is derived.

For every relevant r≤1 the conditional density equals λ₀/r³. Use r̂=(λ₀ L⁴/N)^(1/3), optionally capped at one. [Lean and Z3](verify.log) prove relative error below .34% whenever y is good. With r>1 the appropriate inverse has exponent 1/4. For unknown r use the inverse on the branch selected by the observed density, with continuous junction at one. The two-step bins below need only the lower branch on the true scale. The fourth-root continuation for an underestimate of density crossing the junction reduces the error there. Hidden visibility 1/8 at r=1/2 matches the mean rate at r=1 with full visibility, as [Z3](verify.py) checks. This is a mean-rate rival only.

## Bin errors, including correlations with the signal

**A/C.** Set s=2⁻ʲ, j≥1. Select both null depths in [1,2], root at the middle site, and use A in (s/2,s]. The [corrected unit-turn law](../../LAW-0218/mixture.md) requires r≤√(2s)≤1. The site probability of this scale range is P s^(7/4), P≈2.42178. Throughout this range the site bad probability is bounded by b=(1+δ)v(L/√(2s),√(2s))/δ². The first term in v increases as r³ and the logarithmic term also increases with r by differentiation.

For the selected path count Nⱼ, the parent calculation gives E Nⱼ=E₀ s^(7/4) with E₀≈6.82857 from subtraction of the two nested means. The same path-sharing bound E Nⱼ²≤M E Nⱼ with M=10531 holds after restricting to the bin, since the upper bound on additional paths only decreases. Thus the probability of a bad survey conditional on a bin hit is at most PMb/E₀. The maximum net weight is 2^(3/4)/(4π²K s^(3/4)), K≈1.723056. Cauchy applied to Nⱼ and the bad indicator intersected with the required scale range bounds the fraction of the target s/8 exposed to a bad reading by

    8·2^(3/4) √(M E₀ P b)/(4π²K).

This measures exposure to possible calibration error. The true bad flag itself requires knowing the hidden scale. No censoring of such launches is assumed.

| L=10⁸ in supplied units | Site bad probability cap on eligible scales | Conditional bad probability cap given a hit | Weighted fraction at risk |
|---|---:|---:|---:|
| j=1 | 1.96×10⁻⁹ | 7.32×10⁻⁶ | .00366 |
| j=4 | 2.57×10⁻¹⁰ | 9.60×10⁻⁷ | .00133 |
| j=16 | 7.47×10⁻¹⁴ | 2.79×10⁻¹⁰ | .0000226 |
| j=64 | 4.35×10⁻²⁸ | 1.63×10⁻²⁴ | 1.72×10⁻¹² |

[Arb bounds](verify.log) include smaller windows. For L=10⁴ the first two conditional bounds exceed one and provide no guarantee. The largest survey uses a four-volume of 10³² chart units. Success at small s conditions on very rare high-density universes. One fixed universe does not populate all bins.

## Calibration versus actual transfer

**A/P/C.** A transmitter can use the capped first weight min(1,r̂)/(2πc₀) with fallback 1/(2πc₀) at N=0, c₀≈.756806 the hard saturated sheet. It has the stated accuracy on eligible good scales. Its conditional one-step mean need not be exactly right after finite-window errors. At the next vertex apply the desired net weight 1/(4π²D(A)) divided by the actual transmitted first weight stored in memory. [Reader.memory](Reader.lean) proves cancellation, so all dyadic two-step mean errors from scale estimation are **exactly zero**, with precisely the original finite second moment and occupation budget. This needs uncapped internal gain, exact memory and the supplied turn rule. A single common scale estimate between settings is unnecessary.

Alternatively, for exact ensemble first-step normalization use the constant 1/(2π c_mix)≈.16999415, c_mix=c₀(2/5+1/11)/(2/7+1/9) by the site law. This sacrifices conditional first-step normalization. Both first-step rules have finite absolute second moment. At small r, the unthinned saturated degree in a bounded depth range is O(r⁻²) by packing. Conditional binomial thinning gives second moment O(r⁻²), integrable against r^(5/2)dr. At large r the unthinned degree is bounded. Neither rule infers the angular or lift tags from a finite unlabeled order. Measuring the scale in chart units still uses externally defined cubes, their volume and an absolute rate law. A fundamental metric remains compatible.

The seven Lean declarations use Mathlib 4.19.0. The Palm and arithmetic reductions, partial summation and packing are analytical. The certificates concern the displayed bounds. No trials were run.
