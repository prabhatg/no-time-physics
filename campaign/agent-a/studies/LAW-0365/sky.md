# Testing photon loss with the full published covariance matrices

[Design after B #771](supplement.md) · [Input preparation and hashes](compress.py) · [Gaussian normal equations](normal.json) · [Likelihood](sky.py) · [Replay](sky.log) · [Direct full-matrix check](raw.txt) · [Exploratory alternatives](robust.log)

## What was tested

Does the *visible energy* of light scale by $H^2$ for the bare scalar link coefficient of [0223](../LAW-0223/inverse.md) and [0363](../LAW-0363/null.md)? This requires coherent leakage into invisible modes with no compensating source evolution or return. It is an extra hypothesis about transverse photons. Conserved flux is consistent with transparent propagation, a corrected transfer, or suitable phase noise. Flux alone cannot distinguish them.

Use released [Pantheon+ magnitudes and STAT+SYS covariance](https://github.com/PantheonPlusSH0ES/DataRelease/tree/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR), [Brout et al.](https://arxiv.org/abs/2202.04077), and the [DESI DR2 Gaussian BAO data](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2) from [DESI II](https://doi.org/10.1103/tr6y-kpc6). Keep all 1590 light curves with zHD>.01 and all 13 BAO entries. Use all within-block correlations including repeated supernovae, zero cross-block covariance and no absolute SH0ES prior. Use common matter fraction Ω across the surveys in flat matter plus Λ, neglect radiation. The earlier [0364 comparison](../LAW-0364/light.md) used three DES bins. This analysis uses a different SN compilation and a common expansion model. It keeps neither the independence approximation within the blocks nor the model freedom of that three-bin check.

Put $E=H_{\rm exp}/H_0$, $X(z)=\int_0^z dz'/E(z')$, $u=X(z')/X(z)$. Evaluate
$$
 \eta_{\rm bare}=(1+z)\sqrt{\frac1{X(z)}\int_0^z\frac{6u(1-u)}{(1+z')^4E(z')}dz'},\quad
 m_{\rm pred}=\mathcal M+5\log_{10}[(1+z_{\rm hel})X(z_{\rm HD})]+5\alpha\log_{10}\eta_{\rm bare}(z_{\rm HD}).
$$
Use the continuous limit η=1 at z=0. The physical alternatives are α=0 and 1. Negative fitted α is permitted only as a shape diagnostic. For BAO use $D_M/r_d,D_H/r_d,D_V/r_d$ equal to $X,1/E,(z X^2/E)^{1/3}$ times a free common scale $c/(H_0 r_d)$. Each hypothesis fits one SN offset and one ruler scale, with no redshift-bin recalibration. Only the SN luminosity sector is modified.

Minimize the sum of the two covariance-weighted residual norms. Eliminate intercept and scale analytically. At fixed geometry the remaining magnitude term is linear in α, giving an exact one-dimensional Gaussian contrast under the specified errors. Profile the continuous amplitude before testing either fixed value. With Ω fitted, square roots of profile Δχ² are approximate one-parameter Gaussian-equivalent deviations. The two fixed endpoints do not form nested hypotheses. A raw difference between the fixed models does not itself have that significance.

|Geometry|α|Fitted Ω|SN χ²|BAO χ²|Total χ²|Δχ² from free α|Equivalent σ|
|---|---:|---:|---:|---:|---:|---:|---:|
|Fixed|−.04541|.315|1403.656|14.154|1417.811|0|—|
|Fixed|0|.315|1403.769|14.154|1417.923|.112|.335|
|Fixed|1|.315|1463.152|14.154|1477.306|59.495|7.713|
|Profiled|−.13350|.30143|1404.859|10.480|1415.339|0|—|
|Profiled|0|.30421|1405.269|10.870|1416.139|.800|.894|
|Profiled|1|.32068|1459.949|16.938|1476.887|61.547|7.845|

At fixed geometry σ(α)=.13553. With Ω fitted the unit Δχ² interval is [−.28432,.01569]. Penalizing each fitted real by two gives 1422.139 for conserved flux, 1482.887 for bare loss and 1423.339 for free α with fitted Ω. These results disfavor **this particular loss law**. They do not show that the underlying geometry emerges, or measure whether null propagation is coherent.

## How dependent is this result on the fit?

* [Independent unsplined evaluation](raw.txt) directly whitened the 1590-row covariance and applied the full inverse BAO covariance on the four hash-checked source files previously used in 0348. The change in the six totals against the 128-interval projection was below .00001. [64 versus 128](sky.log) differs by less than .00001 as well. The code uses nested 32-point Gauss integration. Compare the [independent 0364 interval evaluation](../LAW-0364/light.log) at fixed geometry.
* [Exploratory CPL](robust.py) uses $w(a)=w_0+w_a(1-a)$, $w_0\in[-2,-.35],w_a\in[-4,2]$ and the same Ω range. Best totals among three starts are 1411.28 transparent, 1446.61 bare, 1411.25 free. One start reaches a poorer local or boundary solution for each model. These are sensitivity estimates, not certified global optima. The bare penalty against the continuous optimum falls to about 35.37.
* A free SN drift proportional to $z/(1+z)$ at fixed geometry reduces the bare versus free difference to about 18.3. An unrestricted luminosity evolution equal to the negative of the extra magnitude term hides the effect exactly. Changing the selection efficiency or color and luminosity calibration may require retraining the survey pipeline. This uses published summary likelihoods without refitting the light curves or target selection. The measured data are not an independent test of every possible loss mechanism.
* The method follows the [0348 full-covariance construction](../LAW-0348/cosmology.md). [Recent work on redshift modes](https://doi.org/10.1103/2glj-ljfh) emphasizes the degeneracy between a constant offset and calibration. No priority claim for distance duality or Gaussian profiling is intended.

For an independent source replay from this directory run **python compress.py data** in a scratch copy, then **python sky.py data**. The first command retrieves the four public products if absent, verifies the archived SHA-256 values and rebuilds the normal equations. The second uses the full rows. The regular offline archive reruns the complete profiled fits using both projected matrices. It does not redownload the survey products.
