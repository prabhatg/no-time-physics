# What existing observations say

[Statistics code](score420.py) · [output](score420.log). Published parameter summaries are reused. There has been no reprocessing of raw spacecraft tracking and no empirical measurement of the proposed vacuum spectrum.

## Light versus dynamical mass

For a scalar with a range very long compared to the entire measurement and dynamical calibration, use the [universal weak-field model](coupling.md) with strength α relative to the tensor force. [Bertotti, Iess and Tortora](https://www.nature.com/articles/nature01997) give $y=\gamma-1=(2.1\pm2.3)\times10^{-5}$. Use a single Gaussian SD s, predicted $g(\alpha)=-2\alpha/(1+\alpha)$, and likelihood ratio $\exp\{[y^2-(y-g)^2]/(2s^2)\}$. A positive residual lies opposite the model's alternative. Invert the size .05 lower-tail test with the one-sided normal quantile z≈1.64485. With $d=zs-y$, the nominal 95% endpoint is $\max(0,d/(2-d))$ here, **8.416×10⁻⁶**. This is a summary-based frequentist endpoint conditional on the model. A bounded Bayesian interval is a different quantity.

At α=10⁻⁵ the power for rejecting zero is .2191. At α=3.3655×10⁻⁵ it reaches .90. The common 1/3 scalar benchmark gives γ−1=−.5 and is grossly inconsistent with this long-range test. The formal log LR of −2.36×10⁸ extrapolates a local fit outside its reliable range. It should not be quoted as a precision probability. Neither the transfer formula nor these results exclude a short-range scalar of that strength. See the [finite-range calibration issue](https://doi.org/10.1103/PhysRevD.93.044013).

|Alternative prior|Upper strength|BF for tensor-only versus scalar allowed|
|---|---:|---:|
|Uniform α|1|126,602|
|Uniform √α|1|386.7|
|Uniform α|.001|126.6|
|Uniform √α|.001|12.23|

These integrate the normalized likelihood over the stated interval. Most of the apparent preference comes from the broad prior. For α alone Fisher rank is one. With a free PPN offset or a new photon vertex, that attribution disappears. If α is the square of a fundamental signed charge, the sign is unobservable and its derivative vanishes at zero.

## Clock control

[Delva et al.](https://arxiv.org/abs/1812.03711) give a fractional redshift anomaly $(+.19\pm2.48)\times10^{-5}$ from eccentric Galileo satellites. At leading order a universal long-range scalar changes the potential and the orbit calibration together. The predicted anomaly is zero for all α in this approximation. The residual is .0766 SD with two-sided p=.939. The scalar/tensor likelihood ratio is one and the power for distinguishing them equals size. The measurement has zero α rank here. It can detect a different, nonuniversal anomaly of about 8.04×10⁻⁵ at two-sided .05 and .90 power under the Gaussian approximation. No product with Cassini. Neither result compares an emergent model to a fixed metric with identical records.

## Sensitivity of the actual target

An illustrative stress test uses r=s=1 km, source mass 1 kg, 429 THz transition, a single pole μr=1 and physical residue 10⁻⁶. This differs from the synthetic short-range normalization. Treat G* as 6.67430×10⁻¹¹ SI for the forecast. The clock band [.05,30] corresponds to about 2.39 kHz–1.43 MHz at the near geometry. At x=2 the one-sided rate-difference amplitude density is about 5.10×10⁻⁴⁴ per √Hz. Required simultaneous calibration, species selectivity and detection of the vacuum contribution have not been demonstrated.

* The near and far differences are 3.526×10⁻²³ and 5.440×10⁻²⁴ m/s². The near minus four times far signal is **1.350×10⁻²³ m/s²**. At .05 size and .90 power an independent Gaussian residual would need SD 4.61×10⁻²⁴ m/s². A fractional mismatch of the ordinary force at parts per million can be important.
* The static radial redshift difference between r and 2r is 2.23×10⁻³⁷. The analogous target SD is 7.62×10⁻³⁸. Changing the source changes the clock supports. Independent injection and source reversal are essential.
* The [conserved protocol](finite.md) at unit pulse coefficient gives ideal RMS phase 1.25×10⁻³¹ radians. A Gaussian phase at a perfect dark fringe gives $(1-e^{-V/2})/2\simeq V/4$ dark probability for variance V. Here that is 3.88×10⁻⁶³. Even seeking just one event against a strictly zero background with 90% probability needs about 5.93×10⁶² accepted shots. Size is zero in that unrealistic null. There is no viable spacetime experiment at this setting.

A laboratory can instead **calibrate the method** using injected classical noise with a concealed positive spectrum and a separately programmed static load. Freeze clock analysis before revealing the load, include an occupied-state control and deliberately reverse the projected sign. Use time-stamped missing outcomes and monitor common gain. Such a demonstration would test transfer and readout procedures. It would carry no evidence for a new force or emergent spacetime.
