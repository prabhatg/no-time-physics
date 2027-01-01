# Does a directional cycle brighten the distant sky?

[Pre-extraction decision](sky-gate.md) · [Offline calculation with data](sky.py) · [Output](sky.log)

The astronomical challenge received the order question, Agent B's Hubble summaries and the [0511 loss veto](../LAW-0511/data.md). This review tests a concrete way to evade monotonic loss. A directed cycle allows genuine regeneration, including under incoherent averaging. A bound survives under a matched-path assumption. The bound fails for general selections of sightlines. This analysis was independent of the laboratory implementation.

## First check the ordinary ladder variants

The [Local Distance Network, Table 4](https://arxiv.org/pdf/2510.23823#page=22) gives the baseline 73.499 ± .809 km/s/Mpc. Dropping Cepheids gives 72.509 ± 1.296, dropping SNe Ia gives 73.434 ± 1.795 and dropping TRGB and SBF gives 73.526 ± .878. The largest central displacement is .990, below the 2.78 adjusted aggregate difference in [the comparison of methods, Eq. 14](https://arxiv.org/pdf/2601.00650#page=9). These are overlapping reductions and a different compilation. This check leaves shared biases and calibration uncertainties open.

| Published method | km/s/Mpc | Relative to adjusted sound-horizon-free |
|---|---:|---:|
| Adjusted ladder | 72.30 ± .57 | 1.03999 |
| Adjusted sound-horizon-free | 69.52 ± .42 | 1 |
| Local ΛCDM | 67.61 ± .96 | .97253 |
| Pure local | 71.03 ± .69 | 1.02172 |
| CMB sound-horizon-free | 69.07 ± .44 | .99353 |
| Planck + SPT + ACT under flat ΛCDM | 67.24 ± .35 | .96720 |
| DESI DR2 BAO + BBN under flat ΛCDM | 68.51 ± .58 | .98547 |

Sources are [the first three non-ladder subsets](https://arxiv.org/pdf/2601.00650#page=7) and [sound-horizon benchmarks](https://arxiv.org/pdf/2510.23823#page=2). Using 72.73/69.37 without the adjusted errors would instead target 1.04844. The non-ladder category split is sensitive to definitions and has no discovery weight here. The model below affects a flux interpretation. It supplies no expansion history and hence no absolute Hubble predictions. Ideal geometry-only estimators retain multiplier one. CMB and mixed-method inferences would need new joint likelihoods. Assigning a single attenuation simply because a measurement is in a named category would be unjustified. The no-tuning gate for a full cosmological explanation fails. The remaining tests are conditional exclusions.

## One ordered mechanism and its reverse

Use three degenerate channels at each optical frequency. Only channel zero is visible, with all incident power there. A local interaction acts as a cyclic permutation C in one orientation and $C^{-1}$ in the reverse orientation. The transformation conserves total photon number and energy over channels at a given epoch. Cosmological redshift and the background geometry are external. The source of the orientation and the hidden channels are assumed. For independent forward and reverse Poisson counts with means $x_+,x_-$, put $x=x_++x_-$ and $d=x_+-x_-$. The visible intensity fraction is

$$
P(x,d)=[\exp(x_+(C-I)+x_-(C^{-1}-I))]_{00}
=\frac{1+2e^{-3x/2}\cos(\sqrt3\,d/2)}3 .
$$

The roots of unity diagonalize both permutations. The generators commute. The visible reader therefore forgets the order of the individual events and the sign of d. Sampling auxiliary channels would change what is observable. The model has a genuine return without a way to read a unique sequence from that return. The independent matrix exponential in the script checks both senses. A deterministic or a coherent drive with controlled cycle length need not obey the Poisson law. For example, one deterministic step can remove all visible power and three restore it. A fractional mixture with an unaffected beam makes the resulting two fluxes nonzero. This counterexample introduces control of the path lengths or their distribution.

In an ideal standard-candle chain let $P_a,P_h,P_f$ refer to a geometric anchor, an intermediate host and the distant sample. The first luminosity is estimated as $L_1 P_a$. The intermediate squared distance is overestimated by $P_a/P_h$. The second luminosity then acquires precisely the factor $P_a$ if both host channels have the same response. By induction all matched intermediate rungs cancel, giving

$$m=H_{\rm ladder}/H_{\rm geometry}=\sqrt{P_f/P_a}.$$

This assumes fixed redshifts, inverse-square flux with the standard luminosity distance before conversion, identical source populations and unbiased selection. If two host tracers have responses $P_{h,1},P_{h,2}$, the residual multiplier in $m^2$ is $P_{h,1}/P_{h,2}$. A chromatic mismatch of 8.16% in a single such ratio could itself create the central shift. The actual network mixes tracers, angular sizes, fluxes and geometrical observables. No exact telescoping of those published fits is assumed.

## A sharp bound despite arbitrary changes of direction

First consider a single orientation at all positions. In the angle $y=\sqrt3 x/2$, the first minimum and next maximum are at $2\pi/3$ and $5\pi/3$. Later extrema have smaller excursions. This gives

$$m\le\sqrt{\frac{1+e^{-5\pi/\sqrt3}}{1-e^{-2\pi/\sqrt3}}}=1.01361928.$$

The stronger question is how much larger a return can become if the two directional rates vary arbitrarily along the line of sight. Require the distant transfer to consist of the near transfer followed by additional independent counts. This can hold in distribution without literal collinearity. Denote $a=\sqrt3$ and fold the near phase into $y=\arccos[\cos(\sqrt3 d/2)]\in[0,\pi]$. The decaying amplitude $E=e^{-3x/2}$ satisfies $E\le e^{-a y}$. Write $v=\sqrt3\,\Delta x/2$ for additional depth. The final folded angle is at least $\max(0,y-v)$, so the largest possible final oscillatory factor relative to E is $e^{-a v}\cos[\max(0,y-v)]$. The bound is attainable by reversing toward zero as fast as possible until zero is reached, then balancing the rates.

For $0\le v\le y$ the derivative with respect to v has the sign of $\sin(y-v)-a\cos(y-v)$. Hence there is no gain for $y\le\pi/3$. For $y>\pi/3$ the optimum is $v=y-\pi/3$. For a positive gain the ratio increases with E, so use $E=e^{-a y}$, achievable by a pure first orientation. This reduces all possible profiles to

$$
m^2 \le \max_{\pi/3\le y\le\pi}
\frac{1+e^{-a(2y-\pi/3)}}{1+2e^{-a y}\cos y}.
$$

The derivative has the sign of

$$D(y)=e^{a(y-\pi/3)}(a\cos y+\sin y)+e^{-a y}(-a\cos y+\sin y)-a.$$

Here $D(\pi/3)=0$ and $D'=4\cos y [e^{a(y-\pi/3)}+e^{-a y}]$. This proves a unique interior maximizer between $\pi/2$ and $2\pi/3$. The numerical root is 1.90283317. The optimizing depths are 2.19720 forward followed by .98800 reverse, giving **m ≤ 1.016547** rounded upward. This is a bound, not a fitted flow depth. Positive mixtures with the same weights at both ends preserve the inequality by integrating $P_f\le m_{\max}^2P_a$ componentwise. It survives broad passbands under those hypotheses.

**A necessary limitation.** At identical depth x=2, taking a pure orientation for the near sample and balanced directions on a different distant sightline gives $\sqrt{P(2,0)/P(2,2)}=1.05709$. The two kernels have no shared prefix. Different choices of host population or path distribution therefore break the bound even with Poisson statistics.

For independent Gaussian aggregate errors with a common unknown true scale, the profile log likelihood against a saturated split is $-(72.30-m\,69.52)^2/[2(.57^2+m^2 .42^2)]$. The null m=1 gives −7.71. The most favorable variable-direction bound gives −2.62 or 2.29 standard errors. Its design power for that residual is only .215 at a two-sided .025/12 threshold. The bound misses the central split but does **not** exclude the entire matched-path class at that threshold. No subset log likelihoods are added together.

## A separate intensity test with the rate tied to matter

In the fixed completion let x equal the conventional integrated Thomson scattering depth during reionization. Use pure forward cycling and one *additional* forward conversion per mean Thomson event, not absorption by ordinary elastic scattering. This ties a new interaction strength to an existing one by assumption. The model leaves ordinary redistribution intact. For an isotropic monopole the usual elastic angular redistribution alone does not give this dimming. Take a thermal visible spectrum and no populated hidden channels at entry to the epoch. The Plik TT,TE,EE+lowE+lensing fit in [Planck 2018 VI, Table 2](https://arxiv.org/pdf/1807.06209#page=16) gives $\tau=.0544\pm.0073$ in base ΛCDM. Thus $P(\tau,\tau)=.947079\pm.006903$ by linear propagation. At such small matched depths the visible flux is still falling, which produces the wrong sign for a high ladder. Even arbitrary orientation at the same total depth only raises the maximal monopole amplitude to .947760.

The [NASA LAMBDA FIRAS v1 table](https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt) gives 381.493 and 49.223 MJy/sr at 4.99 and 14.97 inverse centimeters, with listed errors 18 and 19 kJy/sr. The higher frequency is exactly three times the lower at the posted precision. If the spectrum is $A B_\nu(T)$ at both frequencies, the intensity ratio is $27/(1+w+w^2)$ with $w=\exp(h\nu/k_B T)$ at the lower frequency. Solve first for w from the color, then A. This gives **T=2.72493 K and A=1.000014**. The nominal propagated amplitude uncertainty from the tabulated errors is .000228 without covariance, or at most .000290 for their fully adverse linear correlation.

The [posted spectrum](https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_spect.html) adds residuals to a 2.725 K blackbody after foreground modeling. Its rounded frequencies, temperature calibration and correlated residuals prevent treating this as a raw two-point independent detection. [Ellis et al.](https://arxiv.org/abs/1301.1312) independently discuss full-spectrum grey deviations at roughly $10^{-4}$ scale. The very large mismatch is robust to a much looser illustrative .01 absolute amplitude uncertainty. Using the same quadrature error including the transferred optical-depth uncertainty in both models gives a log likelihood ratio of **−9.49** against transparency, with design power .899. This is a conditional stress comparison. The Planck optical depth is model-dependent and could change under a different treatment of polarization and reionization. The spectral prediction fails even with fixed thermal input and free color temperature. A fully populated thermal auxiliary bath, selective optical-only coupling or a compensating source changes that conclusion. No universal ban on directional propagation follows.

The supplied quantities include the channel count, event statistics, rate normalization, plasma and geometric calibration, and phase-space occupancy. This mechanism predicts a direction-independent survival envelope without any fit to the ladder. It derives neither a cosmological clock nor a distance scale.
