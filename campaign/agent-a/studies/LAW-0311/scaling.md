# What scales away?

[Finite-order data](fits.log) · [Numerical evaluator](fits.py) · [Spectral enclosure](gaussian.log) · [Bound constants](shell.log) · [Forecast](review-plan.md)

## Interpreting the fit

Fit RMS signal $C S^{-p}$ by least squares on logarithms, each size weighted equally. S in 3+1 is expected proper height divided by ℓ, $(24M/\pi)^{1/4}$ for mean M. S in the 1+1 tests is √n in area units (a constant multiple of height in density units). No common length conversion is inferred. Entries are **C [95% interval]** and **p [95% interval]**, with 2000 whole-order bootstrap resamples within size. [Arb cross-checks](fits.py) recompute logs, exponents and prefactors within 10⁻⁸ on the fixed input floats for every retained resample. This certifies arithmetic. Percentile confidence intervals are approximate, conditional on chosen sizes, detectors and fit form, without simultaneous coverage. Four samples at each largest SJ size give limited leverage. The analytic statements are independent of the regression.

| Test | S range | C | p | Interpretation |
|---|---|---|---|---|
| Strict and all-pairs Wilson absolute bias | 8–32 | 1/e | 0 | Exact on these orders. Ensemble obstruction [proved analytically](loops.md) |
| SJ, no deletion | 5.59–11.18 | 0 | undefined | Exact spacelike silence |
| SJ fixed amplitude cut | 5.59–11.18 | .164 [.021,1.704] | 5.07 [4.19,6.34] | Converges by the p=2 upper bound under stated normalization |
| SJ Weyl rank cut | same | 3.96×10⁻⁵ [6.89×10⁻⁶,.000401] | .62 [−.13,1.82] | Unresolved for dressed kernel on typical orders |
| SJ Weyl lost locality, full Frobenius fraction | same | .000786 [.000539,.001065] | −2.52 [−2.69,−2.39] | Increased on this range. Bounded fraction cannot grow this way forever |
| Signed negative Gaussian mass after removing exponential | 8–64 | .09736772 | 4.990765 | Deterministic Arb fit, radii <10⁻⁸. Exact asymptotic power 5 times exponential |
| Fermion negative norm after smearing | 8–45.25 | .418 [.301,.575] | 1.081 [.974,1.188] | RMS upper bound O(1/S) |
| Negative fermion weight before smearing | same | .066 [.048,.084] | −.060 [−.156,.015] | Persists on the linear test |
| Rank-chain restriction, constant | 15.59–498.83 | .208 [.171,.243] | .493 [.457,.522] | Smooth discrepancy falls |
| Rank-chain restriction, linear | same | .0528 [.0359,.0687] | .679 [.611,.729] | Nonmonotone final three points |
| Restriction operator lower bound | same | .620 [.592,.636] | .047 [.039,.053] | Finite slope misleading. Operator discrepancy tends to one |
| Pooled diamond record error | 8–45.25 | .5 | 0 | Equal pooled counts for the prepared pair |
| Individually indexed diamond flags | same | .000977518 | 0 | Fixed contrast, no added information |
| Signed Gaussian binary reader, unit cost | 5.59–11.18 | .0140 [.0119,.0165] | −.335 [−.410,−.261] | Cannot vanish |
| Same reader, logarithmic cost | same | .0536 [.0400,.0716] | 1.382 [1.246,1.516] | Conditional on future access. No asymptotic efficiency bound for this smooth source |

For the four largest SJ sizes alone the fixed-cut fit is 5.14 [1.87,7.71], Weyl 2.14 [−.49,5.01]. The Gaussian spectral test uses an infinite-volume mean evaluated at seven probe sizes. It is not a finite matrix fit. Neither exact zeros nor analytic constants have sampling error bars. The Wilson ensemble has a [separate binomial bound](loops.md).

## Commutator leakage

With no deletion, J vanishes on incomparable sites by causal composition. This is exact for real compact disjoint spacelike supports. A Gaussian has infinite tails and does not meet this premise. In the samples two probes are supported on $x_1>|t|$ and $-x_1>|t|$ with squared margin profiles. Entire supports are pairwise spacelike. Use each weight at most S/n for a dimension-one field averaged over n events. If the largest deleted absolute eigenvalue of iJ is τ, spectral calculus gives a commutator error at most $\tau S^2/n$ by Cauchy–Schwarz, even for adaptive bounded weights. At n comparable to S⁴ this is O(τ/S²). For Poisson n the probability of falling below half the mean is at most exp(−M/8). No uniform result follows for point detectors or unit Euclidean probes. With full uncut SJ, the observed zero requires no bound on τ.

**An analytical rank result for the two bare signed layers.** Condition on n points in a flat four-dimensional diamond of volume n in ℓ units. Write $T=(24n/\pi)^{1/4}$, $z=(\pi/24)(t^2-r^2)^2$ for interval volume, t the temporal displacement and r here its spatial radius. Given two endpoints, the probability of at most one other point between them is at most $(1+z)e^{-z/2}$ for n≥6, by the binomial void and singleton probabilities. At fixed t the radial measure in $u=t^2-r^2$ is $2\pi r\,du\le2\pi t\,du$. Integrating the bound over displacements gives at most

$$\pi T^2\int_0^\infty (1+\pi u^2/24)e^{-\pi u^2/48}du.$$

Thus the expected number of contributing ordered pairs is O(nT²) and the expected squared Frobenius norm of the bare antisymmetric point matrix is O($n^{3/2}$). Keeping the largest h pairs gives $2h\tau^2\le\|J\|_F^2$. With $h=\lfloor n^{3/4}\rfloor$ the RMS smeared leakage bound is $O(n^{-1/8})=O(S^{-1/2})$. This proves a result for X. The full logarithm involves arbitrarily long chains. The measured dressed Frobenius ratios $\|J\|_F^2/n^{3/2}$ rose from .0477 to .0882 by mean 1024. Transferring the theorem requires a uniform moment estimate for those powers.

**No uniform microscopic result.** Replace every site of the two-by-two incidence $((1,1),(1,0))$ by m twins and take k=64m³ disconnected blocks. Then $n=4mk$, $n^{3/4}=k$. The Weyl rule keeps exactly one singular pair per block in aggregate, with no boundary tie. The zero entry becomes $1/\sqrt5$ in link units on each microscopic pair at that position. Direct [small-block computations](transfer.py) through effective n=1,048,576 use the exact block repetition. This does not disprove the extended smooth estimate.

## Negative spectral contribution for the signed mean

At r=4 use t=ℓ² times invariant mass squared. In the inherited notation put X=$x_1(-t+i0)$ and $f=X+16c\log(1+UX/16)$. The signed continuum density in addition to the massless pole is $-\Im f/\pi$. Negative weight here means the integral of $[\Im f/\pi]_+$ against a **positive detector window**, relative to the unit massless pole seen by that detector. Finite W is always positive. The sign of a dressed continuum response is a separate condition.

The [302 transform and principal-sheet proof](../LAW-0302/spectrum.md) and replayed [Bernstein bounds](signed.log) give onset $b=1.510214644222\ldots$. For $H=\Im X/\pi$ the first derivative is above .131 on [1,2]. The log has the same sign of imaginary part. For t≥1 the inherited exterior inequality gives $|X|\le 5.567t^{-3/4}$, and the log dressing multiplies the imaginary magnitude by at most 1.16. The lip Bessel integral for H has prefactor $1/\sqrt{6t}$ and integrand $u^2J_1(u\sqrt t)(3-4a_0u^4)e^{-a_0u^4}$ up to sign, $a_0=\pi/24$. Differentiate under the integral using $|J_1|,|J_1'|\le1$ from the angular integral. The derivative bound for t≥1 is $(M_2+M_3)/(2\sqrt6)$ where $M_j=\int u^j(3+4a_0u^4)e^{-a_0u^4}du$. [Arb](shell.py) bounds it by 4.454. Thus the negative density is ≤6(t−b) above onset and ≥.131(t−b) up to 2.

For a spacetime Gaussian of squared Fourier amplitude exp[−s(ω²+|k|²)] with $s=S^2$, the ratio of a shell integral to the pole is

$$e^{-st}\frac{\int_0^\infty k e^{-2sk^2}k/\sqrt{k^2+t}\,dk}{\int_0^\infty k e^{-2sk^2}\,dk}.$$

The ratio after removing the exponential is at most $\sqrt\pi/(2\sqrt{2bs})$. For a lower bound restrict t to [b,b+1/s] and k to $[1/(2\sqrt s),1/\sqrt s]$. This retains fraction $e^{-1/2}-e^{-2}$ of the pole integral, and the velocity factor is ≥$1/(2\sqrt{3s})$ for s≥3. Integrating the linear onset gives

$$.004\,e^{-b S^2}/S^5\ \le N_-(S)\le 6\,e^{-b S^2}/S^5,\qquad S\ge\sqrt3.$$

**Certified quadrature.** [gaussian.py](gaussian.py) bisects b with the certified series, changes variables to x=s(t−b), and integrates up to 45. The omitted scaled tail is ≤$6(46)e^{-45}$. With u=2sk² the remaining shell factor uses $u^{1/2}e^{-u}(1+u/(2st))^{-1/2}$. Taylor's theorem bounds the residual for all u≥0 by the absolute next power. The gamma moments and the degree-24 lip tail are padded before the log fit. [Results](gaussian.log) include the negative fraction $3.17949\times10^{-48}$ at S=8. This is a model calculation, not a bound on all detector errors.

**Strictly local smearing.** Convolve p≥3 normalized temporal boxes on [−S,S], multiply by the normalized spatial ball of radius S. On k≤1/(2S) the pole Fourier magnitude is at least $(23/24)^p(7/8)$ by sinc and cosine bounds. On a massive shell use the squared temporal bound $S^{-2p}(k^2+t)^{-p}$ and spatial bound one. Integrating k dk and then $t^{-3/4}t^{1-p}$ gives

$$N_-\le\frac{(1.16)(5.567)b^{5/4-p}}{2\pi(p-1)(p-5/4)[(23/24)^{2p}(7/8)^2/8]} S^{2-2p}.$$

The tighter evaluation in shell.py uses the unrounded log factor. For p=4 and S=8 the bound is $2.24\times10^{-6}$. The larger compact support must be placed spacelike as a whole. A mass cutoff alone would still integrate over unlimited boosts.

## Matter and records

[scale.py](scale.py) takes 128 independent conditional sprinklings per size. Sort by the second null rank, use true normalized first coordinates x and let C have gap weights on covers, mirrored symmetrically. F contains 1 and 2x−1. Measure the most negative eigenvalue magnitude of $F^TCF/n$ (zero if positive), and on the first eight draws also the linear probe of the microscopic negative part divided by n. The free or pure-gauge test uses no fluctuating connection. The [309 dyadic estimate](../LAW-0309/positivity.md) extends to each of these bounded weights since the block absolute value has the same second moment bound. For the mean at lag k use gap t and integrate $t(1-t)^{k-1}$ times the smooth endpoint product over $0<x<1-t$. Replacing the second endpoint by x and restoring the boundary costs $O(\int t^2(1-t)^{k-1}dt)=O(k^{-3})$ per lag, but summing these alone would not prove convergence. Instead sum the infinite geometric series first. Its factor 1/t cancels the gap, leaving the full symmetrized independent endpoint integral diag(1,0). The finite lag weights $1-k/n$ and missing tail cost $O(\log n/n)$ by the unweighted absolute bound. Thus RMS distance is O($n^{-1/2}$), also an upper bound for the negative norm. The earlier microscopic moment lower bound survives first clipping. The rank-chain tests use [310's strip proof](../LAW-0310/fermions.md) in pure gauge. Smooth detectors require weak convergence. Uniformly addressable local modes require operator control. The choice must follow the instrument's access and cost.

Adjoin the nine-event closed 309 pair to each 1+1 order as an independent disconnected component. The two four-layer totals plus population coincide exactly at (9,9,8,5,4) in population-first order for either component. The full profile histograms differ by two removals and two additions. A common sprinkled background cancels. A supplied flag overlap 1/2 therefore gives total overlap 1/16 and error .000977518. For j separately available replicas use overlap $16^{-j}$, with [explicit costs](screen.log). Larger unrelated regions do nothing. The readout is for prepared alternatives, not a claim of natural prevalence.

## Clock and ruler

For a flat 3+1 diamond use $T=(24N/\pi\rho)^{1/4}$. Separately translate equal simultaneous diamonds by distance d. Integrating the sphere overlap $\pi(4r+d)(2r-d)^2/12$ over times with r=T/2−|t| and 2r≥d gives fraction $(1-z)^3(1+z)$ at z=d/T. This decreases strictly on [0,1). At z=.25 the fraction is 135/256. Uniform 1/16 retention halves the mean-count time and leaves the fraction fixed. Selective half retention of overlap points changes the ratio to 135/377. In the four largest samples at mean 2048 the average clock ratio was 1.0034, pooled ruler .2522. At 128 the ruler gave .1713. These are finite, noisy records. Density, alignment, flat geometry and the link from time units to absolute length are inputs. No statistic separates a fundamental metric producing the identical joint record law.
