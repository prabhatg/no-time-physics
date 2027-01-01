# Hubble rates without a Hubble fit

[Decision before scoring](gate.md) · [Model](mechanism.md) · [Code with inputs](forecast.py) · [Results](forecast.log) · [Actual estimator audit](review.md)

**Status.** The frozen hypothesis gives numbers without fitting any Hubble measurement. It fails to justify those numbers for the actual mixture of estimators. Gate 2 stops the explanation here. The following are the original idealized forecasts, preserved to show where the candidate fails. The earlier Hubble summaries were known. The ratio match has no discovery standing.

## Input scale

[Cooke, Pettini and Steidel (2018)](https://doi.org/10.3847/1538-4357/aaab53) obtain $100\omega_b=2.166\pm.015\pm.011$ for their theoretical nuclear rate and $2.235\pm.016\pm.033$ for the empirical rate. These are alternatives on shared deuterium measurements. Combine each pair of errors in quadrature. [DESI DR2 II, Table V and Eq. 17](https://arxiv.org/html/2503.14738v1) reports $\Omega_m=.2975\pm.0086$ from BAO alone for flat ΛCDM, with the ruler scale free. This external measurement constrains relative geometry. We use no Hubble value or calibrated sound horizon to set the central rate. The fit still assumes an expansion family, tracer corrections, physical redshift and standard BAO evolution. The resulting conditional scale is $H_*=66.09390\pm.99657$ km/s/Mpc with independent first-order propagation,

$$
(s_*/H_*)^2=\tfrac14[(s_b/\omega_b)^2+(s_m/\Omega_m)^2].
$$

The log-ladder multiplier $m=1.04375094$ follows from six optical modes. The primary scale times m is $68.98557\pm1.04017$. Both input uncertainties are common to all rows. The empirical reaction rate gives **67.14 and 70.08**. The [2024 BBN abundance update](https://arxiv.org/abs/2401.15054) at $\omega_b=.02218\pm.00055$ gives **66.88 and 69.81**. Neither replaces the frozen input. Adding a conventional .06 eV neutrino with $\omega_\nu\simeq.06/93.14$ to the primary cold and baryonic matter gives 66.26. This is an illustrative matter-budget correction, without recomputing the transfer functions.

## Retrospective confrontations

Observed and central predicted H are in km/s/Mpc. The z column divides observed minus forecast by the quadrature sum of nominal observational and calibration SEs. It is a sensitivity diagnostic where measurements overlap or the estimator map fails. The last two columns give natural log likelihood versus a saturated mean at fixed combined error, and power for a hypothetical repeat at that absolute residual and the locked two-sided size. The latter describes design sensitivity at an observed effect, never evidence in addition to z.

| Method | Published H | Frozen H | z | log L ratio | Power |
|---|---:|---:|---:|---:|---:|
| Adjusted ladder | 72.30 ± .57 | 68.99 | 2.79 | −3.90 | .226 |
| Adjusted ladder-independent sound-horizon-free (SHF) | 69.52 ± .42 | 66.09 | 3.17 | −5.02 | .353 |
| Local ΛCDM | 67.61 ± .96 | 66.09 | 1.10 | −.60 | .007 |
| Pure local | 71.03 ± .69 | 66.09 | 4.07 | −8.29 | .701 |
| CMB–SHF | 69.07 ± .44 | 66.09 | 2.73 | −3.73 | .208 |
| Planck + SPT + ACT under flat ΛCDM | 67.24 ± .35 | 66.09 | 1.09 | −.59 | .007 |
| DESI DR2 + BBN | 68.51 ± .58 | 66.09 | 2.10 | −2.20 | .073 |
| Local Distance Network baseline | 73.499 ± .809 | 68.99 | 3.43 | −5.87 | .452 |
| Without Cepheids | 72.509 ± 1.296 | 68.99 | 2.12 | −2.25 | .077 |
| Without SNe Ia | 73.434 ± 1.795 | 68.99 | 2.14 | −2.30 | .080 |
| Without TRGB and SBF | 73.526 ± .878 | 68.99 | 3.34 | −5.56 | .417 |

[Comparison of methods, category table, Eq. 14 and Appendix C](https://arxiv.org/pdf/2601.00650#page=9) supplies the adjusted means. Under the paper's independence calculation the pair 72.73 ± .39 and 69.37 ± .34 gives a ratio 1.04844 and about 6.5 SE. Use the adjusted ratio **1.03998849** instead. Internal categorization changes the nominal 2.89 SE subset tension to 1.50–3.11 SE. The model predicted the same central H for all three. It failed to recover their ordering and gets no credit from the internal comparison. The two sound-horizon comparisons come from the [Local Distance Network abstract and conclusion](https://arxiv.org/pdf/2510.23823#page=2), with 7.1 and 5.0 SE against its own baseline. They do not use the adjusted pair as their reference. The LDN variants come from its Table 4. They share many data. The DESI observation overlaps the predictor. See [covariance-aware acoustic test](review.md).

**Why the ratio looked promising.** If the absolute scale is profiled out only as a diagnostic, the Gaussian residual is $(72.30-m\,69.52)/\sqrt{.57^2+m^2 .42^2}$. It is 3.926 for unity and −.364 for six modes. The respective log likelihoods relative to unconstrained means are −7.708 and −.066. A free differential zero point can fit exactly. Conditional on the six-mode shift and 69.52 as a design reference, the power against a common scale is about .75 at the multiplicity threshold. Even perfect agreement with the target ratio would allow the wrong absolute scale. Both primary rates are low by over 3 km/s/Mpc. Under independent group errors and a single shared Gaussian calibration, the bivariate quadratic discrepancy is 10.19 for the candidate versus 32.93 for the same density model with no optical shift. The log densities in the chosen H units are −6.65 and −18.01. This restrictive reference is not a full standard cosmology fit. A timed apparatus with the same flux law ties the candidate exactly.

**Estimator failure.** The [independent review](review.md) explicitly propagates surface brightness fluctuations, photospheric sizes, geometric distances and weights. The log-candle formula does not transfer unchanged. In particular the no-SNe-Ia path is much closer to a geometric plus fluctuation measurement. The same-domain stress calls for 66.09 there, or 3.58 nominal SE below the datum. Do not use the 68.99 entry as a successful prediction for that path. Resolving all aggregate responses would need selection, topology of shared calibrations, source spectra and covariance information beyond the model. No response was fitted to a category label after inspection.

**Crossover test.** Set the number of independent blocks to $1+\lfloor D_M/L_{\rm eq}\rfloor$, with $L_{\rm eq}=c\sqrt{\omega_r/2}/(100\omega_m)\simeq105.46$ Mpc for $\omega_r\simeq4.18\times10^{-5}$, including relativistic neutrinos. The resulting ladder factors are 1.0000, 1.0292 and 1.0375 at redshifts .023, .05 and .15. Extending the clock hypothesis this way predicts sharp decreases of .04712, .01543 and .00766 mag in the mean flux-derived modulus at redshifts .02337, .04700 and .07089 after subtracting smooth geometry. A shift in smoothing length would shift these locations. These steps are consequences of an imposed floor function with no microscopic derivation. They are a falsifier of this completion, not observed features. The same-band treatment of the anchors and the saturation of all distant objects are especially fragile. A physical equality scale was supplied. No new ruler was measured.

## Independent sectors and statistics

The dust postulate requires $\omega_c-5\omega_b=0$. [Planck 2018 VI, Table 2](https://arxiv.org/pdf/1807.06209#page=16) gives .1200 ± .0012 and .02237 ± .00015 for those two densities. The residual .00815 exceeds 4.17 SE even with the largest linear SE .00195 over all correlations. For zero correlation it is 5.76 SE. Normal power at the worst correlation is .737, log likelihood relative to the saturated contrast −8.73. This is a consistency failure under the assumed standard transfer and approximate Gaussian errors. A new recombination law or altered stress changes the calibration itself. The ratio is a previously published cosmological constraint, so the [stellar calculation](stellar.md) is the separately frozen external veto.

The [0507 selection](../LAW-0507/anomaly-gate.md) counted six candidate anomalies including the recoil comparison. Later attempts tested neutron tagging, matter and field comparability, spectral and magnetic diagnostics, directional responses and the ladder. The fixed budget of 64 allows up to eight named decision contrasts for each of the seven checkpoints 0507–0513 plus eight reserve slots. It covers the six initial nominations and our focal calibration, ratio, absolute-rate, density and stellar tests under that allocation. It is a prospective cap for these designated tests, not proof of an exhaustive historical trials count. Subsets, alternate rates and sensitivity cases cannot earn discovery credit. Earlier model search, selection of the six labels with the Hubble target known, and reuse of data preclude a campaign-wide discovery p-value. Use .025/64 two-sided (3.54634), .025/128 for the lower scatter tail. At known SE s and alternative displacement Δ, normal power is $\Phi(|\Delta|/s-3.54634)+\Phi(-|\Delta|/s-3.54634)$. SE below $|\Delta|/4.82789$ suffices for 90%. [Calibration](anchor.md) and [stellar](stellar.md) give the separate nulls and powers. No cross-table summation.

## Comparison with current work

* [Axion early dark energy with SPT, ACT, Planck and DESI](https://arxiv.org/abs/2507.23355) reports a 3.6σ residual with the three CMB datasets and a 2.3σ residual after adding DESI. The shift depends on combining probes. The present model changes a late optical estimator and matter density, with no early scalar dynamics.
* [Modified recombination with ACT DR6 and DESI DR2](https://arxiv.org/abs/2606.06495) finds that varying the electron mass can reconcile the CMB-only comparison in that analysis but fails to fully reconcile the combination with BAO in the perturbative regime. The associated matter density shift matters. Our result likewise needs an absolute and a relative test.
* [JWST versus HST](https://doi.org/10.3847/2041-8213/ad1ddd) constrains differential crowding. Shared calibration and a physical gain affecting both telescopes can cancel. The stellar scatter and fluctuation statistic therefore test different premises.
