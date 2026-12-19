# Does counting predict an extra cosmological signal?

[Agent B review 702](https://github.com/prabhatg/no-time-physics/pull/702) · [Extension protocol](B-plan.md) · [Distance calculation](sky.py) · [Scores](sky.log) · [Amplitude grid](posterior.dat) · [Finite identities](Sky.lean)

## What counting buys

A Poisson process in nested four-volumes V has mean and variance ρV. Give each event an independent mean-zero action mark of variance $\sigma^2$, with conversion to critical-density units absorbed in σ. Then $P(V)$, the accumulated source, has variance $\rho V\sigma^2$ and covariance proportional to the smaller volume. Thus the source density $P(V)/V$ has RMS $\sigma\sqrt{\rho/V}$. This is the scale argument explored in [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274). In a finite count space the conjugate variable can be introduced by Fourier transformation. [Sky.lean](Sky.lean) proves norm preservation, inversion at one component and the phase under a cyclic shift for four count residues and real input amplitudes. Fourier duality alone does not imply the stochastic marks, action scale or coupling to geometry.

The previous vacuum variance grew with density for a local derivative operator. It is neither the integrated action variance nor a calibration of σ. The same density dependence permits different mark normalization and different correlations. For a stationary short-range stochastic field, the double integral of its connected covariance over a large volume scales as volume times the *integral* of the covariance, which can even vanish at nonzero point variance. The measured local fluctuation therefore supplies no value for the cosmological amplitude.

Set $A=\sigma\sqrt{\rho/V_0}$ for present past-cone volume $V_0$. For a Gaussian independent-increment limit condition on today's density $1-\Omega_m$. The conditional mean of the density is constant, and the centered process δ has

$$\langle \delta_i\delta_j\rangle=A^2\min(q_i,q_j),\qquad q_i=V_0/V_i-1.$$

For $V_i\le V_j$ subtract the common endpoint covariance from $\rho\sigma^2/V_j$. This gives the displayed Brownian covariance in q. Use $E^2=H^2/H_0^2=\Omega_m(1+z)^3+1-\Omega_m+\delta(z)$. Use a fixed flat reference Ωm=.30 to compute $V=(4\pi/3)\int^{t} a^3(t')(\eta(t)-\eta(t'))^3 dt'$ in Hubble units. [Code](sky.py) integrates the first four conformal-distance moments back from a matter-dominated approximation at log(1+z)=18 toward today. No radiation or feedback of δ on V. These are significant differences from a self-consistent everpresent Λ history.

This is a conditional background model. Its source varies with epoch. A separately conserved vacuum fluid with exactly p=−ρ cannot do that. A physical completion needs energy exchange or an effective pressure and smoothed time dependence. Brownian paths do not have a pointwise equation-of-state derivative. The distance model makes no perturbation prediction. A continuum stochastic source with the same covariance remains indistinguishable.

## Observational inputs and fit

Use six anisotropic [DESI DR2 pairs](https://arxiv.org/abs/2503.14738) from Table 1 preserved in LAW-0275, Git blob 82c19761a701427a9304069104d158014558713a. [Input](bao.dat) contains redshift, transverse distance and error, radial distance and error and their correlation. Compress to log transverse over radial distance by first-order propagation including the reported within-pair correlation. Assume independent bins. The prediction is $\log(E(z)\int_0^z dz'/E(z'))$. The isotropic bin and absolute sound horizon are excluded.

Use the original [Pantheon](https://arxiv.org/abs/1710.00845) release, 40 binned measurements. The [magnitude data](sn.dat) retain columns zcmb, mb, dmb of [lcparam_DS17f.txt](https://github.com/dscolnic/Pantheon/blob/master/Binned_data/lcparam_DS17f.txt), Git blob 1a9a8865a09ebc5dca570cd2a8965c3747e7f3c0. The [covariance](sncov.dat) adds squared statistical errors to the diagonal of [sys_DS17f.txt](https://github.com/dscolnic/Pantheon/blob/master/Binned_data/sys_DS17f.txt), blob 72e60029c45a18e775bbf6b8935d3dab58417c4d. The two redshift columns agree. Use relative luminosity distances with one free additive magnitude. There is no independent calibration of H0 or decomposition of Ωm. This is a compressed, partial distance comparison.

Take derivatives R of both predictions with respect to the same δ nodes. The integrated distance perturbation is $-\frac12\int\delta(z)E^{-3}(z)dz$. Integrate out the Gaussian history to obtain $C=C_{\rm obs}+A^2 R\min(q_i,q_j)R^T$, including the induced cross-survey block. Profile the offset with this covariance. Retain the log determinant relative to the measurement covariance in the deviance. Testing selected random seeds would give a different likelihood.

|Model|Ωm|Additional parameter|Deviance|Deviance + 2k|
|---|---:|---:|---:|---:|
|Flat ΛCDM|.298139|none|45.467|49.467|
|Constant w|.295731|w=−.98519|45.420|51.420|
|Conditional count fluctuations|.298139|A=0|45.467|51.467|

At the optimum the shift in Ωm and hence in cold matter **if the baryon fraction in critical units is held fixed** is zero to the reported resolution. No independent dark matter measurement follows. The penalty is a descriptive comparison, with a boundary optimum at zero and a nonregular variance parameter. The two-point score difference is weak. No detection.

With uniform Ωm on [.15,.45], uniform A on [0,.15] and a flat marginalized offset, the A median is .01745 and the one-sided 95% quantile is .07031. Increasing the distance mesh from 300 to 600 and halving both parameter steps changes the quantile by .000037. Arb encloses the interpolated quantile conditional on the rounded log weights and rechecks profiled deviances given the numerical matrices. It provides no interval guarantee for cosmological systematics. The posterior average replicated residual tail is .468 after projecting the offset. Nonlinear path substitution at the upper quantile gives median whitened discrepancy .390 and 95th percentile 1.242 in norm. Treat the reported limit as approximate and specific to the linearized conditional model.

## Can it generate today's dark energy?

At the upper quantile the required endpoint is about 9.98 unconditioned standard deviations from zero. In contrast, A=.7 makes it typical but 77.73% of 4096 simulated conditional paths hit nonpositive expansion square on the sampled interval. We retain invalid paths and do not use the small-noise likelihood to score that amplitude. This tension is a diagnostic. The conditional posterior does not give odds against a fully evolved zero-drift universe.

[Zwane, Afshordi and Sorkin](https://arxiv.org/abs/1703.06265) studied phenomenological histories. [Das, Nasiri and Yazdi](https://arxiv.org/abs/2307.13743) found that some realizations improve supernova fits and that their Model 1 has difficulty improving on ΛCDM with CMB data. Their allowed fluctuations were typically smaller. This study performs no CMB fit and cannot substitute its amplitude normalization for theirs.

For A=.01 the predicted first-order RMS of log H at z=.934 is .00810. A useful target for a radial-distance survey is subpercent differential precision, with the **full redshift covariance** tested jointly. Single-bin scatter cannot establish the process. In a local weak static approximation a change in vacuum density gives fractional clock shift $-\delta H_0^2(r_2^2-r_1^2)/(2c^2)$, where δ is the dimensionless density perturbation multiplying $H_0^2$. A hypothetical .01 shift across one astronomical unit at supplied H0=70 km/s/Mpc gives $6.4\,10^{-33}$. The present conditioned process itself has zero residual at z=0. Neither clock nor ruler emerges from these imported standards.

## Independent audit after scoring

An independent reviewer checked the shared data with separate quadrature and a dense covariance calculation. The flat and constant-w deviances were 45.466928 and 45.420284. The fixed Ωm=.298139 noise check at A=.07031 gave 56.23759, within .00003 of the original computation at the quoted precision. The reviewer also challenged the prior. [Reweighting](audit.py) the saved marginal grid by A for a uniform prior on variance over the same amplitude range moves the [95% quantile](audit.log) from .07031 to .10979. The corresponding endpoint scale falls from 9.98 to about 6.39. Neither number is a rejection significance. The .7 path failure rate concerns sampled nodes only. Continuous paths could cross between them.
