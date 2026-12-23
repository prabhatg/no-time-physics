# What current measurements can exclude

The [counts-only hypothesis](cone.md) failed its mathematical gate. No species residual follows from it. These are conditional comparisons requested in [#939](https://github.com/prabhatg/no-time-physics/pull/939), using [the supplementary protocol](supplement.md). All observational summaries were public. No new strain processing, population fit or blind observational forecast. The [calculation](tests.py) and [likelihood densities](tests.log) use the following inputs.

## Constant speed and unknown source delays

Let $\delta=(v_{\rm messenger}-c)/c$, $T=D/c$ and t be electromagnetic arrival minus messenger arrival. With intrinsic lag uniform from zero to U and reported uncertainty modeled as Gaussian of SD σ,
$$
p(t|\delta)=\frac{\Phi((t-T\delta)/\sigma)-\Phi((t-U-T\delta)/\sigma)}{U}.
$$
This is first order in small δ. Compare zero with a uniform alternative [−W,W], integrating exactly using $J(u)=u\Phi(u/\sigma)+\sigma\phi(u/\sigma)$ as antiderivative. The Bayes factor below is null over free. The interval is the lag-compatible range before smoothing, not a confidence interval.

|Record and baseline|t, σ|U, W|Compatible δ|BF at U, twice U|
|---|---|---|---|---:|
|[GW170817](https://arxiv.org/abs/1710.05834), [40.7 Mpc](https://arxiv.org/abs/1801.06080)|1.74, 0.05 s|10 s, $10^{-12}$|−1.972 to +0.415 in $10^{-15}$|838, 419|
|[SN1987A neutrinos](https://doi.org/10.1016/0375-9474(88)90844-5), [first plate and 51.4 kpc](https://doi.org/10.1103/PhysRevD.108.083040)|11005, 60 s|12 h, $10^{-8}$|−6.09 to +2.08 in $10^{-9}$|2.45, 1.66|

The SN timestamps are 07:35:35 and 10:39 UT, with the quoted minute treated as one SD. The optical plate is a detection time, not breakout. U includes observing latency. This is a sensitivity exercise. The GW calculation fixes distance and ignores the small redshift correction. The collaboration's own distance and emission assumptions give roughly −3 to +0.7 in $10^{-15}$. The published host distance errors are 1.4 and 1.9 Mpc, the historical SN distance uncertainty about 1.2 kpc. Delay scales vary linearly with distance. The prior widths are choices and heavily influence these odds. A proposal concentrated well inside the broad likelihood plateau gets essentially the same likelihood as equality.

The free-lag translation information for a single timing measurement conditional on known intrinsic lag is $(T/\sigma)^2$. After marginalizing a broad uniform lag, two separated edges give expected information $2T^2\int\phi(x)^2/\Phi(x)\,dx/(U\sigma)$, about $6.34\times10^{31}$ and $1.95\times10^{19}$ respectively. The script truncates at ±20 standard deviations. The interior is essentially flat. A Fisher error bar would misrepresent this sample. For a directional one-sided test at size .01 on this lag mixture, let F be its null CDF. A positive translation has power $1-F(F^{-1}(.99)-T\delta)$. At U much larger than σ the 99% power shift is roughly $0.98U/T$ (about $2.34\times10^{-15}$ and $8.0\times10^{-9}$). Calibration of source latency dominates.

If either messenger actually had the delayed rival's narrow-band speed 0.8c, the exact additional flight time is T/4, over $10^{15}$ s or $10^{12}$ s respectively. This version is excluded for observed packets within these launch windows. An earliest, tiny precursor has a different sampling law. The tadpole illustration also fails by many orders if its split is assigned directly to these carriers without counterterms. Neither demonstrates an observed loop coefficient.

## Directional and energy-dependent tests

For individual signed Gaussian summaries x with scale σ compare a zero mean with a mean uniform within ±100σ of zero. Use $p_0=\phi(x/\sigma)/\sigma$ and $p_1=[\Phi((W-x)/\sigma)-\Phi((-W-x)/\sigma)]/(2W)$, with $W=100\sigma$. The wide prior is specified relative to reported sensitivity, not a naturalness prior. Fisher information is $1/\sigma^2$. A one-sided Gaussian score test needs a shift of 4.653σ for 99% power at size .01.

|Readout|Summary used|z|BF zero/free|
|---|---|---:|---:|
|[Nagel et al.](https://arxiv.org/abs/1412.6954) orientation-dependent oscillator frequency|$(9.2\pm10.7)\times10^{-19}$ at 95%, width divided by 1.96|1.685|19.3|
|[Sanner et al.](https://arxiv.org/pdf/1809.10742) Yb ion clocks, published combination dominated by $c_{YZ}$ with coefficient 0.97|$(3.8\pm9.7)\times10^{-21}$|0.392|73.9|
|[Smiciklas et al.](https://arxiv.org/pdf/1106.0738) Table I neutron $c^n_{XY}+c^n_{YX}$ in neon|$(-1.2\pm1.4)\times10^{-29}$|−0.857|55.3|

These are illustrative one-dimensional Gaussian translations of summaries, including a Gaussian approximation for the cavity statistic. The clock combination includes photon convention and boost terms. Neutron extraction depends on nuclear structure. No joint covariance or amplitude likelihood is assumed. They test rotation-dependent combinations of the Standard-Model Extension. One cannot set them all equal to a common isotropic speed offset or multiply these odds.

[GRB090510, Vasileiou et al., Table V](https://arxiv.org/pdf/1305.3463) gives conservative subluminal limits 1.8 Planck energies (linear) and $4.0\times10^{10}$ GeV (quadratic) at 95% including intrinsic effects. For the illustrative axis stencil match $(ka)^2/8=(3/2)(E/E_{\rm QG,2})^2$ with $E\simeq\hbar c k$. This gives $E_{\rm QG,2}=\sqrt{12}\hbar c/a=2.02\times10^{19}$ GeV. There is no linear term. It survives this check. A lower limit alone does not specify a Bayes factor. The burst bound uses cosmological propagation whereas this translation assumes the same local dispersion at each redshift and fixed orientation.

## Retiring the curl law

[0442's curl response](../LAW-0442/locality.md) fails H7's front independently of data. Its vector factor $s/(s+c^2k^2 Z(s)/4)$ tends to zero for fixed nonzero k and a steady current in an unbounded gapless bath at rest. If this applies to all significant modes of an old stationary Earth and p alone sets physical frame dragging, the signal vanishes. That limit is independently in serious conflict with observations.

|Gravity readout|Measured ratio to GR|ln likelihood of zero signal relative to GR|BF GR over fractional change uniform ±1|
|---|---|---:|---:|
|[Gravity Probe B](https://arxiv.org/abs/1105.3456)|37.2 ± 7.2 versus 39.2 mas/yr in magnitude|−13.31|4.18|
|[LARES and LAGEOS](https://arxiv.org/abs/1910.09908)|0.991 ± 0.020|−1227.5|36.1|
|Same satellite estimate, error inflated to 0.10|0.991 ± 0.100|−49.1|7.95|

The satellite uncertainty is a modeled systematic. Treating it as Gaussian, particularly in the far tail, is only a stress test. The gyro comparison alone disfavors zero by about 6×10⁵ to one. A moving bath changes frequency by a term of order k·v. Finite history, rotation, spatial integration and an infrared cutoff can all change the vector result. No universal measured exclusion of all curl media follows. H7b keeps the massless vector response, with negligible massive correction under the stated assumptions. Exact GR and this approximation are indistinguishable here.
