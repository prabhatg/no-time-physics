# Does one vacuum record favor signed count noise?

[Protocol](plan.md) · [Arb and Z3 checks](evidence.py) · [All scores](evidence.log) · [Replay](replay.sh) · [Agent B #484](https://github.com/prabhatg/no-time-physics/pull/484)

**No prior-robust preference.** The same benchmark gives odds of about 3.25 to 1 for a constant under one narrow prior and about 61.5 to 1 for count noise under a broader prior. Matching even the first three Poisson moments leaves the likelihood undetermined. A second, correlated epoch gives a sharper prediction.

## What was scored

A denotes analysis outside a proof assistant. C denotes exact polynomial or interval checks conditional on the analysis. The [LAW-0223 volume calculation](../../LAW-0223/vacuum/README.md) supplies the dimensionless causal past volume V=.1230803430709 ± 4×10⁻¹⁴, Hubble parameter in Planck units H=1.1776×10⁻⁶¹, and positive target d=2.85×10⁻¹²². The volume already assumes the specified flat dust plus constant-vacuum expansion. Fix N=V/H⁴ and σ=1/√N. Time, lengths and rate are supplied. This comparison keeps the geometry fixed in both hypotheses. A fundamental metric is allowed.

**A/C.** In the signed model the count K is Poisson(N) and Λ=(K−N)/N. Take a single bit reporting membership in B=[.9d,1.1d]. The existing 10% forecast convention predates this calculation. It is a deliberately coarsened reading of a known benchmark. It is neither an observational uncertainty nor a fit to independent cosmological records. An exact point likelihood would produce a meaningless resolution dependence when comparing a discrete prediction against a continuous prior. Treat the scale, sign and Poisson mechanism as fixed, and assume no selection by the observer. The comparison is conditional on these inputs. Unknown amplitude, rate, cosmological parameters, intervening correlations, measurement noise or observer selection require their own priors and likelihoods.

For the rival, draw one constant Λ from a normalized distribution and keep that value across epochs. The constant's marginal likelihood is its prior mass on B. For example, for Uniform[−aσ,aσ] it is .1d/(aσ) when B lies inside the prior support. The Poisson band probability is .04434213537. With equal prior model odds, the Bayes factor below is also the posterior odds of the signed prescription against the constant.

| Prior scale for the constant | Uniform, signed | Uniform, positive only | Centered normal |
|---|---:|---:|---:|
| σ | 0.61500 | 0.30750 | 1.00000 |
| 3σ | 1.84499 | 0.92250 | 2.38033 |
| 10σ | 6.14997 | 3.07498 | 7.72797 |
| 100σ | 61.4997 | 30.7498 | 77.0805 |
| One Planck unit | 1.556×10¹²¹ | 7.779×10¹²⁰ | 1.950×10¹²¹ |

Scale means half-width for the signed uniform, upper bound for the positive uniform and standard deviation for the normal. The largest factors result from spreading prior mass over a huge range. At matched normal width the signed count noise and a random constant are almost indistinguishable in one epoch. This conclusion also depends on the record. If the only bit is Λ≥d, the one-Planck-unit signed uniform gives a Bayes factor .47090. None of the four coarsenings passes the predeclared 10 to 1 robustness gate across priors. The one-sided comparison yields no 10 to 1 result in either direction under any tested prior. The 1%, 10%, 50% and exceedance protocols reuse the same benchmark. Multiplying these four scores would double count evidence.

**Statistical meaning.** If p and q are the two band probabilities, the likelihood ratio for bit b is (p/q)^b [(1−p)/(1−q)]^(1−b). Both are fully specified predictive distributions in that experiment. For a fixed unknown constant and an error-free band detector the probability as a function of Λ is a step, constant on each region and nonregular at the boundaries. There is no ordinary differentiable Fisher bound for its location. For a smooth family of bit probabilities p(θ) in (0,1), information per independent trial is p′(θ)²/[p(θ)(1−p(θ))]. The prior width is not estimated here. A fully observed Poisson count would have information 1/N for its mean. Neither experiment supplies independent universes by repeating the detector on the same count. For m independent preparations a sample fraction has two-sided error at most √[log(2/δ)/(2m)] with failure probability δ by exponential concentration for bounded independent bits. At one trial this bound can be vacuous. The interval probabilities below instead use the exact count law up to a certified distributional error.

## Third moment is insufficient

**A/C.** For Poisson counts the first three factorial moments are N, N², N³, so E K³=N³+3N²+N, E(K−N)³=N and standardized skewness is σ≈3.95×10⁻¹²². For the signed proxy E Λ³=N⁻². Agreement of these numbers does not imply the Poisson likelihood.

Here is a finite-support alternative valid for noninteger N. Write k=⌊N⌋, t=N−k, A=nearest integer to .72√N and C=⌈2√N⌉. Draw K=k+Bernoulli(t)+D with D independent. To make the central second and third moments of K both N, set e=N−t(1−t), f=N−t(1−t)(1−2t). For α=0 or 1/2 use the following mixture.

| Mixture probability | Conditional law of D |
|---|---|
| α | ±A with equal probability |
| P=f/(2C³) | −C with probability 2/3 or 2C with probability 1/3 |
| Q=(e−2PC²−αA²)/C² | ±C with equal probability |
| 1−α−P−Q | zero |

Each component has mean zero. Only the second contributes to the third moment. The mixture variance is αA²+(2P+Q)C²=e and its third moment is 2PC³=f. Independence adds the Bernoulli correction. [Z3](evidence.log) checks the polynomial identities. Arb bounds use A/√N in .72±σ and C/√N in 2±σ, covering every possible rounding. All weights are nonnegative, k−C>0 and only +A enters B. Thus two exact count laws at the same N, variance and third moment have likelihoods **0 and 1/4**, versus .044342 for the Poisson law. These witnesses were designed for this one-window challenge. They make no stationarity claim. The earlier infinite-third-moment rivals have one-sided probabilities .198917 and .340407, both with zero mass in B since nonzero standardized jumps have magnitude at least 1−σ.

## A discriminating second record

Assume two nested causal pasts of means N/2 and N with independent Poisson increments, measured without error. The earlier signed proxy uses its own mean. Under a constant, a negative earlier reading is impossible given today's positive band. Under signed count noise the interval calculation gives

    .236020 < P(earlier Λ < 0 | today's Λ in B) < .236033.

This passes the 10% prospective gate. A positive earlier sign alone would have conditional likelihood ratio about .764 against the noiseless constant. A negative sign has zero denominator in that idealization. Real sign errors or systematics would change this sharply.

**A/C.** The two proxies share the earlier count, with covariance 1/N and correlation 1/√2. Let X,Y be the standardized earlier count and independent increment. Today's standardized reading is T=(X+Y)/√2. Under the Gaussian approximation, X conditional on T=u is normal with mean u/√2 and variance 1/2. The conditional probability above is the average of Φ(−u) over the standard normal restricted to [.9d/σ,1.1d/σ]. Bound that average by monotone endpoint sums using exact normal interval masses in Arb, refined from 1,024 to 4,096 cells.

For a Poisson mean M=N or N/2, put h=1/√M. On |j|≤50/h around ⌊M⌋, sum the exact consecutive log mass ratios. Replacing log(1+x) by x for |x|≤51h costs at most x² per term. The linear sum differs from (jh)²/2 by at most 25h. Thus the mass ratios agree with Gaussian grid ratios to factors exp(±10⁶h). Outside this grid the Poisson and Gaussian tails are bounded by 2 exp(−49²/3) each via exponential Markov bounds. Rectangle errors on each monotone half and endpoint rounding cost at most 6h before normalization. The [prior derivation](../../LAW-0223/vacuum/README.md) gives an interval probability error below (4×10⁶+100)h+20 exp(−49²/3) < 10⁻¹¹⁰. This covers closed and open interval endpoints. For the joint event X<0 and T in the band, each section at fixed X or fixed Y is an interval. Replacing the independent increments one at a time therefore costs at most twice this error in the numerator. The denominator uses the total count directly. A frozen history does not establish a conserved stochastic source, a locally measurable earlier Λ or a self-consistent expansion driven by it.

## Challenge to the Occam argument

**A.** Let shared parameter θ have prior π in both models. Add a metric label g with a proper conditional prior κ(dg|θ). If the record likelihood L(data|θ) does not depend on g then the enlarged evidence is ∫ L π(dθ) ∫ κ(dg|θ) = ∫ L π(dθ). The Occam factor for that extension is exactly one. The score in g vanishes wherever defined. Conditional posterior odds for g at fixed θ stay equal to their prior odds. Marginal odds for g can change through prior dependence on θ. For example, take equal prior probabilities for θ=0,1 and P(g=1|θ)=.1,.9 respectively. Revealing θ=1 moves P(g=1) from .5 to .9 with the evidence still identical. A penalty requires different observable predictions or a changed marginal prior. A zero Fisher score at a single parameter value alone does not prove global equivalence.

The script uses 512-bit Arb balls because a positive broad-prior exceedance can differ from one by only 2.85×10⁻¹²². A 240-bit strict inequality check could not resolve this. The output retains all gates, including failed robust preference and the exceedance comparison.
