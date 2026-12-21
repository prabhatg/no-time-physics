# What a Holometer exclusion measures

**Result.** Common shear at the old unit amplitude fails. A specific later spatially coherent scalar model is near the sensitivity of the released 2016 subset. Pure angular noise has zero response there. The entropy of a cut supplies none of these noise spectra.

[Fermilab data page](https://holometer.fnal.gov/) · [2016 release](https://holometer.fnal.gov/data/holo_data_PRL2016.csv) · [local data](holo.csv) · [Arb reduction](transfer.py) · [results](transfer.log) · [independent floating check](check.py) · [sensitivity](check.log)

The public file for PRL 117, 111102 has 2,413 retained bins at .596056–9.99943 MHz. The original SHA-256 is 167c681956e8a386a9fea41900de8a7635050096ee51f0c8e0611fe004a2a7fe. The archive trims trailing whitespace. Use the given vetoes and frequency centers, the real part of the one-sided cross power in m²/Hz and its supplied variance. For adjacent surviving 3.81476 kHz bins set correlation .0287, zero across gaps or beyond nearest neighbors. This truncation and the center-frequency response are approximations. No simulated high-frequency bins. The [2016 publication](https://arxiv.org/abs/1512.01216) used data up to 25 MHz. The later full-exposure bin vector is absent from this download.

## Response dictionary

Write $x=2\pi fL/c_{\rm light}$, $L=39.06$ m, $d=.91$ m, $t_P=5.391247\,10^{-44}$ s and $\mathrm{sinc}(x)=\sin x/x$. For equal straight perpendicular arms and aligned devices use these templates.

1. **Early shear.** Equation 1 of [FERMILAB-PUB-15-521](https://arxiv.org/abs/1512.01216) with overlap gives $T=(1-d/L)L^2t_P\,\mathrm{sinc}^2(x)/\sqrt\pi$. The full analysis gives 4.6σ against unit amplitude with calibration included and a **95% upper limit .44**. Our smaller file is an independent reduction of overlapping data.
2. **Verlinde and Zurek.** [Their Eq. 29 and conclusion](https://arxiv.org/abs/1902.08207) specify angular mode variances proportional to $\ell_p L/[4\pi(l^2+l+1)]$. For a measured arm-difference pattern with harmonic weights $B_{lm}$, integrate its squared weights against these variances. This gives a variance V after beam smoothing. Even fixing V permits a one-sided auto spectrum $Vg(f)$ for any normalized nonnegative g, and a cross-spectrum $\gamma(f)Vg(f)$ for $|\gamma|\le1$. Both zero coherence and complete coherence give positive spectral matrices. A frequency distribution outside the band also evades the test. No universal exclusion follows from the 2019 ansatz.
3. **A dynamical scalar completion.** Use [Li, Lee, Chen and Zurek](https://arxiv.org/abs/2209.07543), Eqs. 44, 45, 59, 64 and 65. Extend their isotropic plane-wave covariance to separated, aligned receivers by inserting the displacement into the spatial difference. Assume a common stationary scalar realization, identical light propagation and synchronized phases. With $c_s=1/\sqrt3$, $\tau=\sqrt{8\pi}t_P$, orthogonal unit vectors $e_i$, $\delta=(d/L)(e_1+e_2)/\sqrt2$ from the approximate diagonal layout in [Fig. 1](https://arxiv.org/abs/1703.08503), the unit-α real cross response is

$$T=\frac{L^2\tau}{8\pi^2 c_s}\sum_{i,j=1}^2(-1)^{i+j}\int_0^1du\int_0^1dv\,\cos[x(1-u)]\cos[x(1-v)]\,\mathrm{sinc}\!\left(\frac{x|\delta+ue_i-ve_j|}{c_s}\right).$$

The factor two from a one-sided spectrum is included. Multiply by $x^2/(1+x^2)$ for their infrared prescription. For coincident instruments angular averaging gives a dimensionless low-frequency term $x^2/(48\pi^2c_s^3)$ before that factor. The unfiltered peak in our grid is .01136 in units of $L^2\tau$. Their definition of Planck length and the [GQuEST design scale](https://arxiv.org/abs/2404.07524) motivate the reduced convention. The numerical strain estimate near Eq. 65 instead resembles use of $t_P$ alone. We expose that factor explicitly. Li et al. report separate approximate 3σ Holometer constraints **α ≲ .6 without and .7 with** the cutoff using the later data. Those are published recasts, with different exposure and normalization caveats. Do not combine them with our fit.

4. **Rotation.** [2204.12080](https://arxiv.org/abs/2204.12080) is by **Ohkyung Kwon**. In the purely transverse prescription the geometric factor $\hat\theta\cdot\dot{\mathbf r}/c_{\rm light}$ vanishes on radial outbound and return segments. Hence zero auto response and, by positivity, zero cross response for this ideal straight pair. Its likelihood is flat in the pure angular normalization. The [separate bent experiment](https://arxiv.org/abs/2012.06939) used real and imaginary residuals and found η below .25 Planck times at 95% for its one-axis model. A two-axis proposal needs its own transfer.
5. **Full shear exposure.** [2017, Eqs. 2–4 and Fig. 3](https://arxiv.org/abs/1703.08503) fit $h^2=\beta_L\,\mathrm{sinc}^2(x/2)+\beta_{2L}\,\mathrm{sinc}^2(x)$ against the strain cross-spectrum with Gaussian real residuals and flat prior restricted by $\beta_L\ge0,\ \beta_{2L}\ge-\beta_L$. The joint 2σ region has $|\beta_L|<.10t_P$, $|\beta_{2L}|<.25t_P$. These are projections of a joint region, with no inferred likelihood for unrelated templates.

## Public-bin likelihood

Use one template at a time. For data y and covariance C the sufficient statistic is $\hat A=T^TC^{-1}y/(T^TC^{-1}T)$ with variance $\sigma^2=1/(T^TC^{-1}T)$. Adopt one shared Gaussian power-calibration factor of mean 1 and SD .10, independent of statistical noise. Integrating that factor yields

$$\mathcal L(A)\propto [\sigma^2+.01 A^2]^{-1/2}\exp\left[-\frac{(\hat A-A)^2}{2(\sigma^2+.01 A^2)}\right].$$

For nonnegative amplitudes reject A above the one-sided 95% root $A-\hat A=1.644854\sqrt{\sigma^2+.01A^2}$. This is pointwise test inversion, with no improper flat amplitude posterior. No trials-corrected discovery is claimed.

|Template|Estimate ± statistical SD|Unit rejection z|95% ceiling|With excess scatter|
|---|---:|---:|---:|---:|
|Early shear|.15219 ± .16180|4.457|.42746|.43487|
|Scalar|.02892 ± .56762|1.685|.97627|1.00235|
|Scalar with infrared factor|−.06205 ± .65479|1.603|1.02818|1.05825|

For $\tau=t_P$ the two scalar ceilings become 4.8943 and 5.1545. For coincident devices under the reduced convention they become .96724 and 1.01692. Reversing one offset component gives .98146 and 1.03461. The null residual χ² is 2547.78 on 2413 bins (nominal p=.0278). The last column explores inflating statistical errors by $\sqrt{\chi^2/2413}$ after seeing that discrepancy. Even this small change removes the nominal scalar unit exclusion. Possible residual correlations, finite binning, gain model, intersite coherence and background subtraction matter. Only a **template-dependent** limit is warranted.

**Arithmetic check.** Arb uses 22-point Gauss integration in each arm variable and a tridiagonal innovations likelihood. Write sinc as an angular average of unit plane waves and the two cosines as averages of phases. Every partial derivative of order 2n is at most $[x(1+1/c_s)]^{2n}<23^{2n}$. Positive weights, the one-dimensional Gauss remainder on [0,1] and a telescoping product bound give total error at most $8\,23^{2n}(n!)^4/[(2n+1)((2n)!)^3]$ before the prefactor, below $1.25\,10^{-20}$. Fitted-statistic ball radii are below $10^{-10}$. The logs print rounded centers. This encloses arithmetic for the specified transfer and covariance. An independent 26-node four-term evaluation and band solver reproduce it.

**Next measurement.** Vary arm geometry and baseline at fixed common calibration. Near 2 MHz the shear, scalar and filtered scalar responses are 1.6834, .46818 and .34098 in units of $10^{-41}$ m²/Hz. A calibrated difference at the same amplitude would require error below $4.24\,10^{-43}$ m²/Hz for 3σ separation of the two scalar prescriptions. With amplitude unknown use multiple bands and retain cross phases. GQuEST's photon-counting design tests the scalar spectrum with a different readout. No network-to-noise coupling has been derived.
