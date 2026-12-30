# Independent optical audit

## Which lifetime is observable?

[Young et al., Nature 588, 408–413 (2020), Fig. 4a–c and Methods](https://doi.org/10.1038/s41586-020-3009-y) compare strontium-88 clock atoms in separate optical tweezers. I checked the [published text and figure caption via an indexed copy](https://www.academia.edu/76651860/Half_minute_scale_atomic_coherence_and_high_relative_stability_in_a_tweezer_clock) and the [preprint](https://arxiv.org/abs/2004.06095), whose corresponding figure is numbered 5 in the [indexed manuscript](https://www.academia.edu/108743557/Half_minute_scale_atomic_coherence_and_high_relative_stability_in_a_tweezer_clock). This audit uses published summaries. It does not reconstruct the fits or independently validate the error bars.

| Quantity | Fitted or inferred 1/e time | Role |
|---|---:|---|
| Central 4 × 4 sites, correlating each atom against the remaining array, $C_A$ | 14.6 ± 0.7 s | Directly relevant signed pair average |
| Ramsey contrast of the array | 19.5 ± 0.8 s | Different estimator with shared inputs |
| Single-atom coherence | 48 ± 8 s | Inferred using the other measurements and a model |

The first two fits include Gaussian and exponential decay. Only the first enters the main test. It is the longest of these three readings with the direct pair mapping required here. It is neither an exponential rate measured in isolation nor the duration of a specific longest shot. Using the single-atom result as an independent additional measurement would double-count the observations.

In ideal product preparations the two off-diagonal elements are $A_j e^{i\phi_j}$. Averaging a common final pulse phase in the two-site spin product gives $2A_1 A_2\cos(\phi_1-\phi_2)$. This is the real part of twice the exchange coherence, with the ideal aligned product pair initially at 1/2. Common phase noise cancels. Relative frequency offsets can cause negative contributions. Fit decay includes ordinary loss of population and differential phase coherence.

## Bound with a physical stopping rule

Use $\nu=429\,228\,066\,418\,008.3$ Hz, the [direct neutral strontium-88 optical frequency measurement](https://pmc.ncbi.nlm.nih.gov/articles/PMC4671017/). Its uncertainty and tweezer shifts are negligible in the sum of two carrier frequencies. A millihertz shift can matter greatly in their difference. Applying the update rule to **bare optical gaps** is a substantive physical assumption. Applying it only to the rotating-frame detuning would give a different test.

Put $u=\alpha(1-f)$ and $K=4\pi\nu$. In the equal-gap competition model, choose the reference weight $R$ so that $N/R=T$ represents the measured dark interval. This calibrates the model with the laboratory clock. For a quarter turn the single-site weights $a=(1-f)2\pi\nu$ contribute $iaZ_n$ and $-iaZ_n$ to the recursion for the remaining $n$ reference events. Their sum vanishes. A joint update leaves the pair unchanged. Thus $(R+2a)Z_n=RZ_{n-1}$, $Z_0=1$. For general positive angles the cosine loss replaces $2a$ by $Ku$. At fixed $T$ the predicted factor is

$$Z_N=(1+KuT/N)^{-N}\le (1+KuT)^{-1}.$$

Independent phase noise of the stated form cannot be undone by unrelated ordinary noise. A bound on the fitted crossing requires a positive, initially aligned average, no positive detection pedestal, no ongoing re-preparation, no selective retention by phase, and no compensating dynamics. Under these conditions all other reductions only tighten the bound. The envelope applies also to unequal positive gaps using their minimum carrier as a lower bound, since unshared detuning adds nonnegative damping and the imaginary part only increases the denominator modulus. Assume the fitted 1/e crossing estimates the physical crossing and interpret the quoted width as Gaussian. The lower one-sided .025 endpoint is 13.2280 s. Consequently

- $u\le 2.40825\times10^{-17}$ for any positive integer $N$.
- $u\le 1.40154\times10^{-17}$ for a sharp reference, $N\to\infty$.
- The independent quarter-turn model gives an upper crossing of $3.19\times10^{-16}$ s. At 14.6 s its most favorable normalized factor is $1.27\times10^{-17}$.

These are conditional envelope bounds. The experimental Ramsey sequence has a commanded dark interval. The one-event shutter is an extra permissive model, without independent evidence for its broad waiting distribution. A sub-femtosecond loss would also threaten the driving pulses. Assuming ideal pulse preparation and immediate readout favors that model. A normal likelihood extrapolated from a fit near 15 s cannot provide a reliable extreme-tail significance for that radical alternative.

## Heterogeneity and geometry

If the initial signed correlation is only $r$ of the sum of absolute initial pair amplitudes, replace $e-1$ by $e/r-1$ in the arbitrary-$N$ numerator. For $r=0.8$ the bound relaxes to $3.36\times10^{-17}$. Unknown additive correlated readout errors or time-dependent pair selection can invalidate it altogether. Repeating the sequence with one site's analysis pulse reversed and running a matched blank cycle would help identify common offsets.

Even with aligned pairs, the data need not bound every site. Suppose normalized pair weights are fixed and nonnegative. At the true crossing, pairs with $u_i\ge 3/(K T_{\rm low})$ contribute at most 1/4 each in units of initial contrast. The remaining fraction $p$ contributes at most one each. Hence $1/e\le p+(1-p)/4$, so at least 15.7% of the initial pair weight must have $u_i<4.205\times10^{-17}$. This weak inference does not require uniform sharing.

The measured array pitches are 1.5 and 1.2 μm. If $f(d)=\exp(-d/\xi)$ and $\alpha=1$, using the smallest distinct site-center distance gives $\xi\ge4.98\times10^{10}$ m under the arbitrary-$N$ bound. This is a cost of a specific hypothetical synchronization law. The data do not measure correlations at astronomical baselines. A shared phase source, a deterministic balanced schedule, or a small event angle can avoid that interpretation. Site coordinates and the range law are supplied.

## Intervention and timed rival

For full sharing the rapid-reference prediction at a definite detuning $\Delta\nu$ is an extra factor $\exp(-2\pi\alpha|\Delta\nu|T)$. As a scale illustration, 7.15 mHz for 15 s gives 0.510 at a quarter turn. Young et al. reported a diagonal sub-ensemble frequency difference of 7.15(18) mHz. This is an ensemble phase estimate with inhomogeneous site shifts, **not** a measured two-site visibility at one detuning. The illustration is outside the score. Vary an imposed shift on a fixed pair symmetrically about resonance, keep mean frequency and power controlled, and reconstruct both quadratures. Unresolved shot-to-shot detuning rounds the cusp.

A timed Markov process with three Poisson channels for the two single kicks and the joint kick, stopped on the $N$th independent reference jump, reproduces the event model. A clocked controller could also issue simultaneous common phase kicks. Common-mode protection by itself establishes no ontology of time. Fully joint kicks across separated sites need a physical common cause or a nonlocal rule. Even pre-shared randomness can implement the minimum-rate overlap at different local settings via a common marked Poisson stream with local intensity thresholds.

[Independent calculations](opticalcheck.py) use only the Python standard library.
