# A different noise model for the coherence test

[Protocol](plan.md) · [Arb and Z3](check.py) · [Results](check.log) · [Replay](replay.sh)

**Independent statistical challenge to [review #492](https://github.com/prabhatg/no-time-physics/pull/492).** Suppose the detector directly estimates three linear responses with additive noise. This differs from observing a pair of Gaussian variables and computing their sample covariance. In the additive instrument a rank-one physical signal need not give a rank-one noisy estimate. All figures are design calculations.

Every attempted exposure gives a vector (R,M,G) of unbiased readings. Exposures are independent, the same pulse is repeated, and all three entries have Gaussian errors of unit variance with common known pairwise correlation c in (−.5,1). This can represent a simultaneous readout or a matched triplet of settings with shared noise. Count three settings per attempt in the latter case. Work on a single positive-kernel channel with calibrated sign. The true means are (r,h,g), r,g positive and C=h²/(rg)≤1. A positive mixed signal is assumed. A negative mixed coupling would require separately fixing its orientation.

## Exact sampling law

Write bars for averages of n exposures. When either diagonal average is nonpositive, declare the ratio undefined. On the remaining data take Ĉ=M̄²/(R̄ Ḡ) without clipping at one. Given R̄=x, Ḡ=y, the conditional law of M̄ is Gaussian with

    a=h+c(x−r+y−g)/(1+c),     s²=[1−2c²/(1+c)]/n.

Let p(x,y) be the bivariate normal density with means (r,g), equal variances 1/n and correlation c. For z≥0 the unconditioned probability of a valid result with Ĉ≤z is

    ∫_{x,y>0} p(x,y) [Φ((√(zxy)−a)/s)−Φ((−√(zxy)−a)/s)] dx dy.

The remaining invalid probability is 1−∫_{x,y>0}p. This follows by conditioning the normal vector and integrating a symmetric interval. There is a tail above one even for C=1. The conditional mean of the ratio on valid shots diverges for any finite n since the denominator approaches zero with positive density and the conditional second moment stays positive. A raw average of ratios is a poor estimator. Use all exposures in a linear contrast instead.

## An exact design for balanced arms

Assume r=g=m, an unknown common intensity. Define S=(R+G)/2, D=S−M, q=m(1−√C), v=3(1−c)/2 and w=(1+c)/2. D has mean q and variance v. The common average B=(R+M+G)/3 has mean m−q/3 and is independent of D. R−G supplies only noise. Hence at fixed known covariance with unknown common mean, D is efficient for q. With m known exactly, the control S−m instead reduces the variance for estimating the mixed mean to 1−c²/w.

At the unit design m=1 the one-sided rule D̄>3√(v/n) has size α=Φ(−3)=.001349898… for the entire balanced null, and power Φ(q√(n/v)−3). For general m use q=m(1−√C) in that power. The table shows the minimum attempts to attain 50% power (median) and 1−α power (both error rates at most α). They are the ceilings of 9v/q² and 36v/q². Arb checks each integer boundary.

| Error correlation | C=.99 median | C=.99 high power | C=.999 median | C=.999 high power |
|---:|---:|---:|---:|---:|
| .5 | 268,649 | 1,074,594 | 26,986,499 | 107,945,994 |
| 0 | 537,297 | 2,149,187 | 53,972,997 | 215,891,987 |
| −.25 | 671,621 | 2,686,484 | 67,466,246 | 269,864,984 |

**Failed forecast.** I expected the c=.5 median design to cost more than the rough 540,000 and 54 million estimates. Positive correlation cancels in the contrast, halving the required exposure relative to independent readings. The first calculation rejected the frozen inequality. The replay reports its two false outcomes. Either estimate is insufficient for the high-power version.

A weaker distributional assumption is independent centered contrasts with sub-Gaussian proxy v. Then Pr(|D̄−q|≥t)≤2 exp(−nt²/(2v)). At the midpoint between null and design alternative, the sufficient exposure is ⌈8v log(2/α)/q²⌉. This is a fixed-design confidence bound. Selecting a momentum or stopping time after seeing results requires a new error budget.

**Information.** At an interior C the efficient Fisher information per attempt for C with m profiled is

    I_C=m² / {4C [v−2(1−√C)(w−c)+(1−√C)²w]}.

To see this, change coordinates from the two mean parameters (m,q) measured by S,D with covariance (w,w−c,v) to C=(1−q/m)². Contract the gradient with that covariance and invert. For a fixed threshold model C=1/(1+λa) with known positive kernel ratio a, I_λ=I_C a²C⁴. A free threshold and weight leave only their product with the kernel at one momentum. At the physical boundary the one-sided contrast calculation is exact without invoking a regular likelihood limit.

## Gains, drifts and an unequal-arm test

With coherent but unequal positive gains the balanced statistic has null mean (√r−√g)²/2. Z3 verifies this nuisance bias and positive-arm uniqueness under a fixed mixed gain. The raw ratio cancels consistent channel rescaling. A free cross-channel gain does not cancel. Multiplying the mixed reading by √.999 in the mean model reproduces the entire C=.999 law from C=1 when the noise is added afterwards. The fitted signal gain must be checked independently. A gain of .999 alone fakes deficit .001999.

If the calibration includes a zero-mean Gaussian mixed offset of rms .001 drawn once per experiment, the contrast-only test instead has variance v/n+10⁻⁶. Its maximum mean separation in standard deviations is q/.001. For the smaller deficit that is .50013, so no number of shots gives median 3σ detection by this rule. An unrestricted constant offset is exactly confounded in this model.

For unknown unequal arms but consistent gain, form the symmetric 2×2 matrix of sample means with off-diagonal M̄. With probability above 1−α the Gaussian error vector lies inside a whitened ball of radius 4, since the corresponding χ₃ upper probability is .001134 rounded up. Its matrix operator norm is at most ε=4√(2 max(1−c,1+2c)/n), by the Frobenius norm. Reject a rank-one null if the lower eigenvalue exceeds ε. For the unit balanced alternative the true lower eigenvalue is q. Power ≥1−α follows when 2ε<q by the minimum Rayleigh quotient. At c=.5 the resulting conservative sufficient counts are 10,188,736 and 1,023,487,936. No finite uniform power guarantee holds if gains can approach zero.

## Bayesian comparison

Use the same proper prior uniform on [.7,1.3] for the mean of B under both hypotheses. Let the null have q=0 and the alternative q uniform on [0,1], independently of that mean. This yields positive coherent arms under the null and admissible nonnegative mixed responses under the alternative. Independence of B and D cancels the nuisance integral. For x=D̄, s=√(v/n), the Bayes factor for the deficit model against the null is exactly

    BF₁₀ = √(2π) s exp(x²/(2s²)) [Φ((1−x)/s)−Φ(−x/s)].

At the alternative mean x=q, c=.5 and median-power exposure it is .37651 for C=.99 and .03757 for C=.999. Under this broad prior even a 3σ reading can favor the point null. At the corresponding high-power exposures the factors are about 137,501 and 13,719. This is a prospective likelihood comparison, with no observed outcomes. Alternative priors on the hidden weight, a different noise model or gain uncertainty change the comparison. Evidence for a deficit by itself does not select a hidden species over multiple visible channels.

All exposures count attempted triplets. The pulse, kernel, scale, gain and sampling conditions are supplied. This instrument yields no independent duration or length. A fundamental metric with the same law of readings is allowed.
