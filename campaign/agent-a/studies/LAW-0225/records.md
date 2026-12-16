# Two readings from an impulsive gravitational wave

[Protocol](followup.md) · [Geometric and confidence checks](records.py) · [Scores](records.log) · [Off-center extension](asymmetric.md) · [Certificate](certify.log)

## Duration

Use the disk branch of [the null pulse](pulse.md), radius R and integrated momentum E. Subtract the constant potential at the axis by a common shift of v. Within the disk the impulse coefficient is κr², κ=4GE/R², since Δr²=4. Outside, the logarithmic continuation is below the same quadratic. Take the axis observer through the center. Its two endpoints have u=−h,H and total shifted v separation W, with one intermediate tag at the impulse on the same geodesic. Here H,h,W>0. Its proper duration satisfies T²=2(h+H)W. Require d=h+H−κhH>0 and a waist inside the disk.

A causal curve costs at least half the integral of squared transverse speed in v, less κr²/2 at the crossing. Straight segments extremize each side. Minimizing over the crossing point gives the upper cost from radius r at u<0 to the final axis point as (1−κH)r²/[2(H−u+κHu)]. The initial cost is r²/[2(u+h)]. The quadratic continuation can only make the trip easier. Every feasible crossing is inside the disk under the waist condition, so the continuation gives the true diamond. No coordinate transformation through a focus is needed.

Integrate the remaining v width over the transverse plane. The ratio F of volume to πT⁴/24 is

    6 J / [d (h+H)²],
    J = ∫₋ₕ⁰ (u+h)(H−u+κHu) du + ∫₀ᴴ (H−u)(u+h−κhu) du,
    F = 1+2κh²H²/[d(h+H)²].

For h=H set t=κh. Then F=(4−t)/(4−2t). In this same source model tR²/h=4GE and χ=t pR² log(b/a)/h. These relations are a consistency test only if the additional factors are independently known. A co-located half-coupling copy preserves the pulse geometry.

The reader receives the full count N, the two interior counts N₋,N₊ split at the marked axis event and an independent flat calibration count N₀. Fixed tips and tags are excluded from Poisson counts. Each side of the impulse is flat. At mean counts,

    A = N₋^(1/4)+N₊^(1/4),      T/T₀=A/N₀^(1/4),      F=N/A⁴.

The additive duration requires a geodesic with a physically supplied tag at the impulse. A bent worldline would report the sum along a different observer. No coordinate is handed to the reader. If tagging moves off the impulse, one of these two intervals may itself be curved. The naive whole-diamond fourth root overstates T by 7.46% at t=.8.

## Transverse distance

Choose a separate geometric target, the diameter D of the cross-section where the two null fronts meet on the impulse. The maximal radius obeys r²=2WhH/d, so (D/T)²=4hH/[d(h+H)]. For equal halves this is 2F−1. With an independent ruler panel, estimate D/T₀ as (A/N₀^(1/4))√(2F−1). Its transverse metric is Euclidean on the null slice after quotienting the null generator. Calling this the distance between **two specific markers** requires the added fact that they are antipodal. Two points separated by angle θ have distance D sin(θ/2), and the three diamond counts cannot tell that angle. The test predicts the maximal diameter and does not independently select antipodes.

At t=.8 the flat rule understates this distance by 16.76%. At H/h=2 and κh=.4 the symmetric formula predicts squared ratio 131/99 rather than 40/33. After that failure, using r₀=N₋^(1/4)/A gives the general identity

    (D/T)² = 4r₀(1−r₀) + 2(F−1).

[Z3](certify.py) excludes a violation for all positive affine halves before conjugacy. This assumes the tagged axis observer remains geodesic. If its incoming and outgoing v slopes differ, their durations need not divide in the same ratio as their u spans. The asymmetric check is at the level of means only.

## Shared counts and evidence

In the symmetric panel take hw=R²/100 with W=2w. All tested waists stay within R. Let λ be the mean count of a flat interval of the same T. The independent Poisson counts for the two halves and the remainder have means λ/16, λ/16, λ(F−1/8). This is a disjoint partition of the underlying process. The total overlaps the halves. The profile Fisher information for t after fitting λ is λF′²/[8F(F−1/8)], F′=1/(2−t)². This follows by eliminating the scale in the Poisson information matrix. The flat reference is a separate reading, not a known equality supplied to the estimator.

For λ=10⁶,10⁹,10¹² and a reference of the same expected size, all four counts N,N₋,N₊,N₀ have relative error ≤δ=√[48 log(160)/λ] except with probability .05 per design by Poisson tails and a union bound. Put r=(1+δ)/(1−δ). The relative clock interval is [r^(−1/4),r^(1/4)], and the ratio F̂/F is in [1/r,r]. Propagate those separately through the square root. For t=0,.05,.2,.4,.8,1.2 the first tested 1% guarantee is 10⁶ for duration and 10⁹ for diameter. At 10⁶ the diameter enclosure is inconclusive for all six, even in the flat cell. It is a sufficient bound, not a minimum sample theorem.

At t=.8 a selector that retains all half events and only 21/29 of the remainder recovers the entire flat three-count law. It needs membership information unavailable to a strictly local past-only reader. Its role is to expose reliance on visibility. An uncalibrated density rescales every absolute answer.

## Does a metric prior pay a penalty?

Give both interpretations the same distribution for the visible counts. A normalized extra independent prior over a silent metric label integrates to one. At fixed count-shape probabilities the disjoint count likelihood factors into a multinomial and a Poisson total. For total mean with Gamma(shape 2, rate b) prior, predictive probability at n is (n+1)b²/(1+b)^(n+2). Synthetic totals 0,3,10 all give Bayes factor one when b=1 in both interpretations. This applies to any reading derived from the counts, including both panels. Changing the fundamental-model rate to 2 gives 9/16, 243/128 and 531441/16384 for the full count data. This sensitivity comes from different observable scale priors. It does not distinguish origin stories for a common metric. With a correlated prior the marginal odds of a label can change through the shared parameter. [Instrument.nullFisher and odds](Instrument.lean) prove the constant-likelihood score and conditional cancellation. Identifiability of a distance functional from a specified record distribution leaves the ontological question open.
