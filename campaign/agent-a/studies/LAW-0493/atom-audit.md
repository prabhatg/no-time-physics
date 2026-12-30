# Independent apparatus audit · A source can hide two different clocks

I read the [decision record](gate.md), the inherited LAW-0492 analysis and the two earlier CSVs. I derived the contact-count transform and coded [a separate check](atomcheck.py) without using a LAW-0493 author evaluator. The two-quadrature test uses the inherited conservative norm construction with a new implementation. These comparisons reuse known data.

## Finite hold and smoothing

Take the sharp independent laboratory reference limit. Write $N$ for a Poisson count of mean $2Jt$ and $M$ for the outputs. At $N=2l$ exactly $l$ impulses occurred, while at $N=2l+1$ the number is $l$ or $l+1$ with equal probability. This gives $E[M]=Jt$ and $\mathrm{Var}(M)=Jt/2+(1-e^{-4Jt})/8$. If $\phi=Fd/(\hbar J)$ and $v=e^{i\phi/2}$, averaging the even and odd terms gives

$$
E[e^{i\phi M}]=\cos^2(\phi/4)e^{2Jt(v-1)}+\sin^2(\phi/4)e^{2Jt(-v-1)} .
$$

Thus the fast loss mode cannot be omitted by assumption. It is negligible at these exposures. The two-term law is exactly realizable at the level of a single-hold mean by a mixture of two ordinary phase-jump streams at twice the output rate with phases differing by π. Such a rival uses a different impulse or phase mechanism. The same one-time measurement cannot count actual contacts.

For k contacts with uniform independent emission position in each cell, at $N=kl+r$ the conditional gain is $e^{il\phi}[1+(r/k)(e^{i\phi}-1)]$. Factoring out $e^{iN\phi/k}$ leaves a k-periodic sequence. Its discrete Fourier transform gives a convex sum of exponentials $e^{kJt(e^{i\theta_j}-1)}$, where $\theta_j=(\phi+2\pi j)/k$ and

$$
w_j=k^{-2}\left|\sum_{n=0}^{k-1}e^{in\theta_j}\right|^2 .
$$

To verify the weights, expand the square and sum $w_j e^{iN\theta_j}$ over j. For each residue only two triangular coefficients survive, with multiplicities $k-r$ and r. The code compares this result against direct conditioning in 300 tests. For $|\phi|\le\pi$ the magnitude cannot exceed $\exp[-2kJt\sin^2(\phi/(2k))]$. At fixed small phase this reduces the damping by nearly k compared with one kick per independent contact. This bound uses the total number of opportunities. In particular each spectral branch obeys $D^2+\Omega^2=2kJD$ with loss D and angular rate Ω.

One cannot assert that the maximum admissible J globally maximizes contrast at fixed force. For $J=Fd/h$ the impulses give a full turn and zero loss, but also zero fringe slope. Restricting to the principal high-response regime or checking the slope independently is essential if extending this test away from its fixed J. A bound on one spectral component need not bound a sum with an uncontrolled low-frequency component.

## Scores and assumptions

I used $B=2.588572455\times10^9$ outputs/s, $J=B$, $k=2$, unit initial ceiling, and the earliest exposure of each scan. For constant intercept plus fixed-frequency quadratures, regress either directly (U) or after division by each reported error (W). If fitted quadrature and residual norms are A and L, a pointwise envelope c gives $e=c\sqrt{\sum w_i}$. With spherical Gaussian noise after weighting up to a common scale the upper tail is $[1+((A-e)_+/(L+e))^2]^{-(n-3)/2}$. Invert at .0125. Correlated drift, phase-dependent losses, common kicks reconstructed shot by shot or a clock coupled to the source invalidate the assumed transfer. The data represent surviving aggregates.

| Scan | D per second | Ceiling | Upper p U / W | Amplitude lower bound U / W |
|---|---:|---:|---:|---:|
| Xu 20 s | .61789317 | .00000424125 | .002423 / .00000757 | .004969 / .016802 |
| Panda 70 s | .14665314 | .000034447 | .04788 / .10189 | 0 / 0 |

The Xu comparison fails under both weightings. The Panda comparison fails to exclude the candidate. For the separate Xu fitted crossing at $0.5/e$ the latest allowed crossing is 2.7402 s even with unit preparation. No pooling is justified.

## Record cost and the apparatus

The frozen model fixes a bit and two contact opportunities per output. The bit is generated locally and must be recoverable downstream for the channel budget to apply. A counter observing completed cells alone cannot reconstruct the pending bit. If every uniformly drawn k-way offset is recoverable and independent, its entropy is $\log_2 k$ bits per cell. Under the same channel assumptions the rate ceiling becomes $B/\log_2 k$. At this ceiling the leading loss scales as $\log_2 k/k$ and k=4 barely changes the k=2 loss. The first k passing the necessary Xu amplitude envelope at that rate is 21 U or 30 W. Keeping the rate at B instead gives 5 U or 7 W, a different record assumption. These are conditional thresholds and do not establish a working code.

At B the incident energy per perfectly reflected mark is $1.25245\times10^{-25}$ J. A one-quantum model with this exact fixed energy implies one frequency near 189 MHz. A single monochromatic outward oscillator at fixed photon number has no room for independent labels. Even allowing variation of total occupation with mean proportional to block length gives at most logarithmic entropy growth for one oscillator by the thermal entropy bound. Timing modulation needs bandwidth and an account of impulse spread. Extra modes, many-body internal encodings at fixed total momentum or separate storage require their own analysis. The full broadband channel ceiling is deliberately generous. The ideal reflection, cold input, support recoil and supply of fresh ordered cells have no demonstrated realization in cesium. Local control, source work, detector dead time, memory resetting and causal travel before decoding all remain apparatus costs.

## A rival invisible in all isolated holds

Choose two independent fair offset bits at preparation and alternate them forever. Every individual cell has the same marginal as the proposed law, so the entire single-hold response at every time, force and separation agrees. Adjacent offsets are independent, giving the same distribution of a single gap G in prerequisite contacts. Yet two successive gaps always sum to four, while fresh offsets give probability one half. Reading this statistic requires an instrument recording internal contact order including the silent contacts. When the offsets themselves are readable, compare bits two cells apart directly. The rival carries only two bits of offset entropy in total and fails the independent-label premise. Unrelated fresh payloads can restore its bit rate without making those payloads the causes of the offsets. This distinction cannot be decided by the reported fringes. A timed realization with the original iid offsets remains exactly equivalent under all interventions specified solely by the same event labels and rules.
