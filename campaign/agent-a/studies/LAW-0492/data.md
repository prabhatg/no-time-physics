# Suspended cesium as a test of event rates

![Measured asymmetry against hold offset and fitted fringes](fringes.svg)

## Inputs and attribution

Reanalysis of 310 **aggregated asymmetry points**, six scans of 25 and eight scans of 20. These are released data products. They do not identify missing launches, correlations between cycles, or individual impulse histories. Files are redistributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), renamed with bytes unchanged. Our calculations and figure are adaptations. The original authors have no responsibility for this hypothesis.

| Deposit and credit | Original name | Copy | Deposit MD5 verified |
|---|---|---|---|
| Victoria Xu et al., [Data for probing gravity by holding atoms for 20 seconds](https://zenodo.org/records/3451459) | Fig2A_rawData.csv | [Xu2a.csv](Xu2a.csv) | 72a22fa671cce2802546ea22f8d924b5 |
| Same | Fig2b_rawData.csv | [Xu2b.csv](Xu2b.csv) | f9dbc976f5f69f6d0e5870f1463a9e20 |
| Same | Fig2c_rawData.csv | [Xu2c.csv](Xu2c.csv) | eb8995325b36f1a5ad67e865dc67eda0 |
| Cristian D. Panda, Matt Tao, James Egelhoff, Miguel Ceja, Victoria Xu and Holger Müller, [one-minute interferometry data, updated deposit](https://zenodo.org/records/15227841) | Fig2 - new.csv | [Panda2.csv](Panda2.csv) | ab87a325bc5f79a7318a9aeb4f371af0 |

The [decision record](gate.md) was [committed before contrast extraction](https://github.com/prabhatg/no-time-physics/commit/25d2110f1bc51dfd85251eef7f47bf8be8910673). Known experiments, retrospective comparison. Primary hold, fallback source, mass, acceleration, 90% threshold, generous preparation ceiling and separate .025 thresholds were fixed. The regression, frequency templates, weighting checks and polynomial diagnostic were developed later. These are conditional calculations and do not have the status of a blind discovery test.

## Matching the physical observable

[Xu et al., Fig. 2A](https://arxiv.org/pdf/1907.03054#page=2) give the output asymmetry and scan the hold time. Use nine lattice periods at 866 nm wavelength, rounded d = 3.9 μm, and a 12.7 kHz analysis template. Convert milliseconds to seconds. The ideal apparatus ceiling is .5. The comparison allows one. The early scan at .211 s, searched on the band .6 to 1.4 times $mgd/h$, gives 12,709 Hz versus 12,730 nominal. The next two give 12,824 and 12,791 Hz. These checks support the magnitude scale. An unconstrained slope at the long hold and its origin in the impulse stream remain unknown. Laser and support phases are real alternatives.

The [proceedings](https://arxiv.org/abs/2301.13315) omit some needed metadata. Use the longer [Panda et al. study](https://arxiv.org/abs/2210.07289) and [published version](https://doi.org/10.1038/s41567-024-02518-9) for the 70 s scan at 1.9 μm. The archived rows have times in seconds covering 380 μs per scan. Interpret the deposited sine fit coefficient 38.7 with time in ms, hence 38,700 rad/s, close to $2\pi\times6202$ rad/s. The first three scans give 6191, 6169 and 6158 Hz in the descriptive search. The archived 70 s fit amplitude is .0270504. It takes precedence over the secondary .0286 value in the earlier [instrument audit](optical-audit.md). No external fit amplitudes enter the regressions. A freely fitted phase and a sinusoidal output cannot determine the sign of the applied force by themselves.

At fixed hold the measured quantity is conditional on retained detections. Under a two-port normalization, $p_+=(1+\text{asymmetry})/2$ among detected atoms. Thus the predicted maximum deviation of this conditional probability from a balanced baseline is half the contrast ceiling. Inferring an unconditional result needs all preparation, loss, no-click and discarded-shot counts. Independent erasure preserves the expectation. Phase-selective filtering can invalidate it.

## The longest scans

Estimate the free intercept and two signed quadratures at each fixed template. Quote the norm of the two coefficients as amplitude. For U use equal weights, for W use inverse squared published errors. The decision depends on testing both quadratures jointly, avoiding a Gaussian error assumption on a positive amplitude. Under the candidate, independent per-atom kicks, passive losses and a sharp clock, at every point in the scan the mean departure from a fixed offset is bounded by $c=\exp(-\Gamma_{\min} t_{\min})$.

| Scan | Amplitude U / W | Maximum c at 90% | Conditional p upper U / W | Outcome at .025 |
|---|---|---|---|---|
| Xu 20.0208 s | .06757 / .08808 | $1.98\times10^{-9}$ | .002419 / .00000755 | Fails both |
| Panda 70.0709 s | .02667 / .02285 | $5.90\times10^{-8}$ | .04714 / .10045 | Inconclusive both |

Use U as an equal-weight comparison and W as a sensitivity, without selecting the more significant one. With a fixed template and Gaussian errors spherical after weighting up to common scale, let A and L be the norms of the fitted quadrature projection and residual after eliminating the intercept. Subtracting any allowed mean changes either projection norm by at most $e=c\sqrt{\sum_i w_i}$. Thus the pure-noise ratio must be at least $(A-e)_+/(L+e)$. The two numerator dimensions and $v=n-3$ independent residual dimensions yield the conservative tail

$$
p_{\rm upper}=[1+((A-e)_+/(L+e))^2]^{-v/2}.
$$

This is uniform over bounded candidate means under that error model. The calculation presumes a fixed analysis direction independent of the noise being tested. A template inferred from the same sample can bias a significance claim. Inverting at .025 gives a Xu U lower bound .007469 on the required peak departure. Even this needs at least $1.059\times10^{10}$ events/s for the 90% response, a minimum 17 channels at fixed power, or at most .2444 independent bits per kick with one channel. These are separate ways to relax a necessary constraint. A working physical channel has not been demonstrated. See [score.log](score.log) and [fringes.log](fringes.log).

**Summary cross-check with different assumptions.** Xu Fig. 2B fits $0.5\exp(-T/\tau)$ with $\tau=8.4\pm0.4$ s. The last supplied point at 15.0507 s for the .516 ms series has contrast .06257 ± .01925. It is a different summary from the 20 s scan. Even starting at one, reaching $0.5/e$ must occur by 1.69148 s in the proposed model. If the quoted τ is a normal crossing estimate with known .4 s error, the profile log likelihood advantage for a free crossing over the boundary is 140.64. One-sided .025 power at the fitted alternative is effectively one in this simplified model. No extrapolated tail probability is warranted. At the lower 7.616 s endpoint one needs 21 channels, or a phase fraction at most .424, or at most .2221 fresh bits at K=1 and 90%. Enforcing the apparatus ceiling .5 raises the channel requirement to 59. The six spatial fits in [Xu2c.csv](Xu2c.csv) lack errors and are descriptive projections only. Never pool these checks with the fringe results.

## Removing the minimum phase response

An exploratory test asks whether any allowed generator can sustain enough oscillation across a late scan. Allow a baseline polynomial of degree below m and a fixed sum of exponentials $\operatorname{Re}\sum_j A_j\exp(g_j t)$ with $\sum_j|A_j|\le1$. Require the disk inequality for each component, a common cap rounded up to $2.589\times10^9$/s, and stationary dynamics throughout each hold. Ordinary extra constant damping can be absorbed in the derivative bound using the disk for the kick contribution only if the resulting generator still obeys the bound or the extra factor is constant across the scan. We impose the stated total-generator condition. No phase slope, sign or unwrapping is required of the null.

For $t\ge a>0$ each derivative factor satisfies $|g|^m e^{-\Gamma t}\le (mB/(e a))^{m/2}$ by maximization in $\Gamma$. Chebyshev interpolation over half-width H then gives a polynomial of degree below m within

$$
\delta_m=\frac{2}{m!}\left(\frac H2\sqrt{\frac{mB}{e a}}\right)^m .
$$

Project away all m polynomial directions, use the same p bound with $c=\delta_m$ and $v=n-m-2$. A fixed sinusoid is a sensitive direction for measuring the residual. The mark model need not generate that frequency. [profile.py](profile.py) uses reorthogonalization. [rawcheck.py](rawcheck.py) independently uses Householder transformations and Chebyshev polynomials.

* In the 252 comparisons (14 scans × 9 orders from 2 to 10 × 2 weights), Xu 5.0408 s gives adjusted bounds .0003224 U at m=7 and .0002606 W at m=8. Xu 10 s gives .00000226 U but fails W. Neither longest scan establishes this stronger result.
* To avoid relying on a fitted frequency, use the nominal $mgd/h$ template as well and count 504 comparisons including the first family. Xu 5 s gives .0006673 U and .0005110 W for this second template. Inverting yields conservative rate floors of 2.879 and 2.939 billion/s respectively. Both exceed the hypothesized 2.589 billion/s. The correction only covers this enumerated search. It cannot account for developing the test after seeing the data.
* The [independent audit](raw-audit.md) tightens the perturbation calculation and tests unknown covariance. Under its 252-comparison analysis the 5 s result tolerates a principal standard deviation ratio up to about 1.69 U or 1.67 W after weighting. There is no independent guarantee of these ratios. The weighted simple sine residual sum at 5 s is about 120 on 22 dimensions. Common scale error cancels, relative misweighting need not.

The derivative test is vulnerable to a coherent drive, scan-dependent preparation, irregular hold gating, nonstationary noise, correlated increments or rapid selection changes. The longest-scan bound needs less structure in its envelope but requires the phase transfer. Neither test identifies which premise fails. Obtain randomized repeated scans, launch-level loss flags, two simultaneous reference ensembles, and independent laser and support phase monitors before a high-confidence physical exclusion. A freely falling control and reversal of the relative branch orientation would help separate an instrumental slope from the force response.
