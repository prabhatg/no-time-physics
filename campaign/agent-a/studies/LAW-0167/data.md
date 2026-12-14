# Does the stochastic history survive the distance test?

**VERIFIED scope.** [Forecast](protocol.md) committed before the new scores, with the published targets and [LAW-0166 comparison](../LAW-0166/survey/README.md) already known. This is a retrospective test. The probabilities are frequencies under specified generators and selection rules. They are neither posterior odds nor probabilities that nature chose a model. In every row all 32,768 generated histories enter the denominator.

## Scale test before calibration

**VERIFIED conditional integration.** Hold the cone fixed to $E_{\rm ref}^2=.3(1+z)^3+.00009(1+z)^4+.69991$ from the bang. Let $D$ be dark density in units of $3\bar M_P^2H_*^2$ and A the [mark coefficient](mechanism.md). At z=0 the cone $x=H_*^4 V$ lies between .1291009 and .1291185. Under the primary A=1 hypothesis the mean count is about $1.126\times10^{240}$ and rms dark density $3.314\times10^{-11}$ eV⁴. Its sign is fair. This is an order-of-magnitude success **given the reference geometry**, which already includes the observed dark density. A prediction of the expansion requires the feedback test.

| A | rms D today | P(.6≤D≤.8) | rms change to z=.01 |
|---|---:|---:|---:|
| 1 | .9277 | .06463–.06467 | .1841–.1848 |
| .5 | .4638 | .05561–.05564 | .0921–.0924 |
| .08π | .2332 | .00473–.00474 | .0463–.0465 |
| .16π | .4663 | .05596–.05600 | .0925–.0929 |

**VERIFIED bounds.** [scale.py](scale.py) encloses conformal increments from endpoint bounds on $1/\sqrt{.00009+.3a+.69991a^4}$, integrates the radial cube exactly with $a^4$ bounded by endpoints and uses alternating Taylor bounds for Gaussian mass. [Log](scale.log). The [independent integration](risk/cones.py) bounds the same cone by integrating the scale-factor power exactly instead. Displayed central values are rounded. At prescribed volumes, with D today fixed to .69991, the probability that D at z=.510 exceeds both today's value and a **positive** value at z=.934 is .113217–.113246 for A=1. This [analytical screen](risk/README.md) has no later expansion filter. The event corresponds to two effective secants on opposite sides of −1. It does not assert a differentiable crossing or a successful fit.

## Two different expansion tests

**CONDITIONAL generator.** [paths.py](paths.py) uses the same matter M, scale H* and Gaussian law in every arm. A=1 is the primary, .5 is an uncertainty-normalization control, $8\pi(.01,.02)$ are fixed alternatives in the conventional Planck-length convention. No realization has its density or ruler optimized.

1. **Fixed volume with one calibration.** Supply D(0)=.69991 exactly. At successive increasing z nodes draw independent increments with variance $A^2\Delta(1/x)/9$ on the reference cone. Use the resulting $E^2=M+D$ for the distance score. The reference volume uses 16,384 midpoint panels per endpoint. This reverse process answers a conditional transfer question. Replacing its cone by a path-dependent cone while retaining those independent increments would be invalid.
2. **Feedback from recombination.** Earlier expansion has matter and radiation only. Initialize four conformal moments at $a=1/1100$ by eight-node Gauss quadrature of polynomials of degree ≤11. Let $m_k=\int a^4(\eta')(\eta-\eta')^k d\eta'$, $x=4\pi m_3/3$. Draw B initially with variance x, or set it to zero in the separate reset control. Evolve toward today. For a positive step $h=(z_i-z_{i+1})/E_i$, translate earlier moments by the binomial theorem and add the new shell $a_{\rm mid}^4 h^{k+1}/(k+1)$ with geometric midpoint in a. Add an independent Gaussian action of variance Δx. This is a causal explicit approximation to feedback. Today neither H nor D is reset. The early unperturbed geometry and the onset are supplied boundary data.

**VERIFIED decision rule.** Reject at the first sampled $E^2\le0$. Retain all failures. [score.py](score.py) tests the six nonduplicated anisotropic entries from [DESI DR2 Table IV](https://arxiv.org/abs/2503.14738), [data](desi.txt). With $F_i=E_i\int_0^{z_i} dz/E$ and measured $(M_i,H_i)=(D_M/r_d,D_H/r_d)$, sum
$$
C=\sum_i \frac{(M_i-F_iH_i)^2}{s_{M,i}^2+F_i^2s_{H,i}^2-2F_i r_i s_{M,i}s_{H,i}}.
$$
The common ruler cancels. This retains within-bin covariance and omits cross-bin covariance, absolute scale, raw survey windows, perturbations and calibration uncertainties. The measured H column is a radial distance ratio, distinct from Hubble rate. Use trapezoids in z at r equal log-redshift steps per interval including 0 to the first bin, plus 32r earlier log steps for feedback. Compare against flat constant D=.69991 on the identical grid. Its score at r=32 is 6.216547, within the inherited continuum bounds. The canonical trial scored 5.165–5.189 and cannot cross. Neither score is an absolute likelihood.

![Counts for the two principal tests](outcomes.svg)

### Frozen r=32 counts per 32,768

| Generator | A | Expanding | D band and expanding | C≤flat | C≤12 | Band and C≤flat | Expanding and peak |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed, anchored | 1 | 4983 | 4983 | 0 | 0 | 0 | 907 |
| Fixed, anchored | .5 | 15206 | 15206 | 1 | 2 | 1 | 2781 |
| Fixed, anchored | .08π | 30362 | 30362 | 10 | 61 | 10 | 5814 |
| Fixed, anchored | .16π | 14934 | 14934 | 0 | 2 | 0 | 2750 |
| Feedback | 1 | 4 | 0 | 0 | 0 | 0 | 1 |
| Feedback | .5 | 8 | 2 | 0 | 0 | 0 | 3 |
| Feedback | .08π | 20709 | 169 | 1 | 8 | 0 | 1457 |
| Feedback | .16π | 4 | 0 | 0 | 0 | 0 | 0 |
| Reset | 1 | 4 | 0 | 0 | 0 | 0 | 1 |
| Reset | .5 | 4 | 1 | 0 | 0 | 0 | 0 |
| Reset | .08π | 21866 | 164 | 1 | 8 | 0 | 1557 |
| Reset | .16π | 6 | 1 | 0 | 0 | 0 | 3 |

**VERIFIED digital scores.** [Raw counts](score.log) · [Sampling intervals](sampling.log). The unit fixed-calibration arm has 3723 positive endpoint peaks before expansion cuts, 907 after requiring expansion through z=2.33 and 466 after also requiring positive sampled D through .934. Positive expansion requires only D>−M. The endpoints alone describe a different event. Under the independent-draw interpretation, zero passes in one preselected row give a one-sided 95% binomial upper limit between .00009141 and .00009143 for **that digital decision**. The bound follows from $(1-p)^{32768}=.05$. It is not a continuum limit or a rejection significance for all causal-set models. The [Wilson estimates](sampling.log) for nonzero counts are illustrative, with z=1.96. Their columns are zero-indexed in score.log flag order.

**UNRESOLVED numerical convergence.** The r=8 and r=32 runs use separate seeds. The .5 feedback survival count falls from 82 to 8, a warning that near-zero expansion cannot be treated by a coarse grid. Finer stress tests were [specified separately](revision.md). At r=128, the unit anchored and feedback arms yield 4326 and 3 sampled survivors, respectively, with zero distance passes. At A=.08π, feedback gives 18213 survivors, 142 in band, three distance passes and **one joint pass**, without the required peak. Thus rarity is not impossibility. No special seed was retained as an explanation.

**VERIFIED bridge correction, CONDITIONAL estimates.** In the anchored arm, given D at adjacent nodes, a Brownian bridge over variance t stays above constant −m with probability $1-\exp[-2(D_i+m)(D_j+m)/t]$ if both endpoints clear the boundary, zero otherwise. Increasing M gives lower and upper products using the left and right node values as m. Conditional bounds are exact for the chosen volumes. [refine.py](refine.py) averages them over a separate sample. At r=128 the mean bounds are .115831 and .116754 for A=1, versus 4453/32768≈.136 passing at nodes. They have sampling error (worst-case standard error .00277 each). Their difference measures bracket width, not sampling error.

**VERIFIED alternate computation.** [volume.py](volume.py) uses log x, for which $d\eta/d\ln x=m_3/(3m_2)$, $da/d\eta=a^2 E$ and the standardized action is an exact Gaussian autoregression. This avoids dividing by a near-zero Hubble rate. Euler updates the moments and a. Interpolate the terminal log step and resample its correct fractional noise. Count censoring by 80 log units. At 128 steps per log x, six unit histories and 14902 smaller-amplitude (.08π) histories reached today out of 32768 each, with 0 and 112 in band and no censoring. [Log](volume.log). These discretizations differ in their clocks and resolution. Survival is highly sensitive and exact feedback probabilities remain open. All scores are binary64 experiments. Rational certificates apply to the analytic controls, exact frequencies and selected sampling bounds.

## Comparison with existing tests

**CONDITIONAL literature.** [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274) identified the amplitude versus negative-density problem. [Das, Nasiri and Yazdi I](https://arxiv.org/abs/2304.03819) found observed late conditions possible but atypical. [Zwane, Afshordi and Sorkin](https://arxiv.org/abs/1703.06265) also considered a bounded tanh transform of a correlated Gaussian history with adjustable amplitude and coherence. Their successful fits do not give the prior frequency for the Brownian action law. [Part II](https://arxiv.org/abs/2307.13743) reports rare successful supernova realizations and substantial CMB difficulty. [Barrow](https://arxiv.org/abs/gr-qc/0612128) constrains locally generated fluctuations through isotropy. The [spatial audit](local/README.md) explains why the homogeneous assumption changes the test. A separate [2026 exploratory Model 1 comparison](https://rmwalke.com/research/everpresent-lambda) carries an implementation warning. Its numerical results are not used. DESI's combined-data preference for the evolving quadrant is model dependent. We do not fit its full data combination.

**VERIFIED reproducibility.** For each numeric log line, [score.b64](score.b64) and [refine.b64](refine.b64) contain base64 of a zlib stream of concatenated packed decision matrices in log order. Each has 11 rows of 4096 bytes, most significant bit first, flag names from score.log. The final switchBefore flag requires sampled endpoint availability, which in forward feedback already implies earlier survival to today. SHA-256 is per matrix. [events.py](events.py) verifies all bits, counts and the decision margins relative to printed scores. Seeds use zero-based indices in protocol order, levels 0,1,2 for r=8,32,128. The generators reconstruct every sampled D path. Set LAW_RAW to a separate directory when running score.py and refine.py to keep per-history scores and selected densities. Missing survivor counts cannot be discarded or replaced by new launches.
