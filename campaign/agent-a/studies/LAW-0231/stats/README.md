# Can an exponent be measured without a shared clock?

[Protocol](plan.md) · [Exploratory follow-up](add.md) · [Evaluator](onset.py) · [All scores](onset.log) · [Agent B #496](https://github.com/prabhatg/no-time-physics/pull/496)

**Only under additional access and calibration assumptions.** B's onset slope survives a common clock rescaling. It needs access to both channels, a reliable onset in each, a matched drive and controlled detector memory. It describes a spatial Fourier mode. At two separated localized detectors there is a propagation front, and the transfer has to be calculated again. A local echo has two propagation factors and a target response. The exposure here cannot be credited to that echo.

## Independent numerical check

In μ units, denote the cross and individual outputs by X and S. Use B's k=.5 and squared masses 0, s=13.1779289617 and t=s/(1−2p), with p=.0086543123993. Instead of integrating B's Green functions, solve each zero-state oscillator by the Taylor recurrence

    (n+1)(n+2)y[n+2] = f[n] − (k²+mass²)y[n]

and sum with residues 1, ±t/(t−s), s/(t−s). A unit massless pole alone is the shared control. The 45 and 82 term results agree to 38 relative decimals at the four checked times in 60-digit arithmetic. This is a convergence check.

For f(u)=sin⁴(πu/2) the ratios at .08 and .16 are 1.24721e−8 and 2.01641e−7. The log base two of their quotient is 4.015004. For sin² the ratios roughly triple and the slope is 4.010103. If f starts as a positive multiple of u^m, integrating against u and u⁵ leaves a ratio with leading coefficient p s t (m+2)!/(m+6)! times u⁴. Only the limiting exponent cancels the common rise. Different onsets in the two drives shift the exponent by their order difference. Two clocks may each take a doubling without sharing a unit in this asymptotic limit, provided each can recognize the correct origin and compare records later. A common additive shift of +.01 on X alone changes the split slope to 3.189. An unresolved sign reversal invalidates the positive-log rule.

**Receiver attack.** Pass the same-leaf output through four stable unit-rate low-pass stages, leaving the reference alone. The slope becomes 3.976093. After this score, allowing the stage rate and gain to vary gives rate .0695953 and post-filter gain 65279.4. This numerical rival matches both split outputs to 48 relative decimals at solver precision. A .04 reading separates 7.77489e−10 from 7.77883e−10 only under exceptional calibration. Higher-order memory can add freedom. The rival spends uncalibrated filter bandwidth and large gain. A broadband reference injected into both receivers would test this premise, and costs a comparison channel. The nominal slope also survives unknown constant relative gain. Arbitrary time-dependent gain can counterfeit it freely.

## Attempts and failures

Assume independent reset preparations. Bin i stores a sign with conditional mean X(actual time)/(2 S(nominal time)), and independently succeeds with probability .8. A missing sign stores zero. There is no late revocation in this stipulated instrument. The mean per attempt μᵢ is .4 times the ratio. Use the actual model's calibrated S, including for the shared massless control. The exact probabilities of +1, −1, 0 are (.8+μᵢ)/2, (.8−μᵢ)/2, .2. Counts in each bin are multinomial. Thus the exact distribution of the reported slope is the product of these two multinomials pushed through log₂(Y₂/Y₁), where Y is the net sign count divided by N. Any nonpositive Y is unresolved. At high positive signal to noise the variance by linearization is

    Σᵢ (.8−μᵢ²)/(N μᵢ² ln² 2).

For small relative errors the second-order bias is [(.8−μ₁²)/μ₁² − (.8−μ₂²)/μ₂²]/(2N ln 2). Neither approximation is reliable near a zero early mean.

Instead test the increasing trend with D=Y₂−cY₁. For ideal timing c=1. Under a flat response with unknown nonnegative constant relative gain the mean is zero. Under the calibrated split alternative the difference is 7.56673e−8. For two equal independent bins a conservative normal variance of 1.6/N gives 5.123e15 attempts **per bin** at one-sided size .001349899 and 90% power. The early mean is then nonpositive with probability about .345. This detects departure from slope zero given the two candidates and proper calibration. It cannot by itself establish exponent four. Fixing both full scales to twice S(.16) and rescaling the difference back to nominal ratios raises the normal design to 1.00513e19 per bin. Unknown attenuation g costs a factor 1/g² in the ideal design, with no uniform finite guarantee down to zero.

### Timing, count and gain costs

For independently bounded sampling offsets let Fᵢ be actual S divided by nominal S. Choose c=max F₂(high)/F₁(low) over the massless and same-tree nulls. Then E D ≤ 0 at every allowed null gain. For the split alternative let d be the minimum mean difference, using the late bin's earliest time and the early bin's latest time. Monotonicity follows because the source is increasing here and the coupled causal responses are positive. Expand the site equations about their diagonal frequencies by iterating the positive link weights. Each diagonal sine propagator is nonnegative throughout these windows, which end before any diagonal first zero. The ordered convolutions converge by the factorial volume bound on a compact time domain.

Conditional on timing and independent detector draws, Hoeffding gives threshold sqrt[2(1+c²) ln(1/a)/N] for false positive probability ≤ a. For miss allowance v require

    N ≥ 2(1+c²)(sqrt(ln(1/a))+sqrt(ln(1/v)))²/d².

For a valid positive log as well, split the miss allowance equally between the trend and early positivity, adding N ≥ 2 ln(2/v)/min(μ₁)². Positive trend then ensures late positivity. This is a sufficient bound. It makes no claim of small relative error on the exponent.

| Timing envelope per bin | Split slope range for means | Sufficient N per bin, trend | Sufficient N per bin, trend and valid log |
|---|---:|---:|---:|
| Ideal | 4.0150 | 1.169e16 | 2.408e17 |
| ±.00001594 | 4.0107–4.0194 | 1.174e16 | 2.417e17 |
| Plus ±.0001 latency | 3.9836–4.0464 | 1.207e16 | 2.479e17 |
| Early counts and latency | 3.8598–4.1703 | 1.417e16 | 2.699e17 |

All numbers are rounded upward for N. Each design requires **two** bins. These bounds include silence and unresolved outcomes, with no post-selection. They assume correct preparation. A mistimed drive, hidden reset cost, unavailable comparison or biased missingness breaks the model.

The parent timing bound at the late window does not transfer automatically. At .08 there are only 2.56e6 expected arrivals when the mean at 2 is 10¹². An observer cannot use the future switch-off. Supply an independent *prior* stop count R at duration 2 and a start mark in each run. Trigger at ceil(R (u/2)⁴). Assume uniform 3+1 Poisson records in the flat evaluator and no density drift. Use at most 10²¹ fixed endpoint and reference checks with combined failure ≤10⁻⁵. The smallest Poisson mean at the bracketing points u/b and ub exceeds 10¹²(.039)⁴. Two-sided multiplicative Chernoff and union give ε=.008862, with b=1.00001[(1+ε)/(1−ε)]^(1/4). On the good event the upper count exceeds threshold including rounding and saturation is excluded with adequate registers. The lower count is below threshold. This yields conservative absolute errors .000357 and .000713 before latency. Reserve 10⁻⁵ from both error budgets. This counts arrival records independently from the much larger number of detector trials. No price for delivering the labels has been derived.

An exploratory ±.1% relative uncertainty on each reference adds factors (1+.001)/(1−.001) to c, 1/(1+.001) to the favorable late term and 1/(1−.001) to the adverse early term. With a known conversion giving a nominal .4 sign mean, at least 161240248 reference shots per bin suffice by Hoeffding and a union bound at another 10⁻⁵ failure allocation. The resulting trend and valid-log bounds are 1.425e16 and 2.705e17 per bin. This assumes correctly aligned reference samples and calibrated sign sensitivity before estimating S. It does not provide a self-calibrating source.

## Synthetic Bayesian stress test

To avoid pretending the log is always observed, encode slope information by the increasing-trend test bit in the ideal normal design. Stipulate independent Gaussian noise with variance 1.6/N for the difference, a common upper-variance approximation. The probabilities of a pass are .001349899, .001349899 and .9 for the shared massless, tree same and tree split hypotheses. Use equal model priors. For the same ordering take **zero-delay direct work contrast** means (1,1,.0074031) and **point null deflection** means (1,8.83880,.821154) at μb=1, from [LAW-0230](../../LAW-0230/README.md). This coherence record concerns pump phase. It differs from the source Gram ratio. Treat continuous estimates as unbounded, with independent Gaussian standard errors .25 and .5 respectively. The synthetic inputs are a pass, .1 and .9. Multiply the bit probability by the two Gaussian densities. In the gain test integrate the deflection mean multiplied by exp(.5Z), Z standard normal, over ±16 standard deviations. The omitted density contribution is below 10⁻⁵⁶.

| log₁₀ Bayes factor | Split over shared | Split over tree same |
|---|---:|---:|
| Fixed calibration | 5.612 | 60.345 |
| Marginalized deflection gain | 5.639 | 8.769 |
| Marginalized deflection alone | .0305 | 3.161 |

The last row discards comparisons requiring a bridge. It still assumes access to a calibrated lens and impact parameter. Contrast cancels a common energy gain, while delay, relative amplitude, phase and pulse shape matter. Deflection avoids pulse phase in the stated null geometry but needs integrated source energy, impact and profile. Unknown common clock scale changes neither an exact limiting exponent nor the energy ratio if the dimensionless drive is held fixed. A common unknown absolute duration can change the dimensionless drive itself. Joint gain correlations, unknown filters, aperture selection and theory uncertainty are absent. These illustrative odds are about an assumed likelihood and invented records, with no observational preference implied.
