# Does a fluctuating vacuum improve the joint distance fit?

[Forecast](sky-plan.md) · [Offline calculation](sky.py) · [Main fits and profile checks](sky.log) · [Unbinned extension](sky-full.log)

**No positive noise preference.** In all four main fits adding a conditional fluctuation to a constant gives the best sampled and optimized amplitude A=0. With Planck distance priors, a smooth evolving mean improves the raw score by 6.11 for binned Pantheon+ and 4.13 for original Pantheon. After the descriptive parameter penalty, neither gain meets the frozen threshold of six. A separate full unbinned check gives a larger improvement for smooth evolution. There is no evidence here for identifying any of it with counts.

## Observations and selection

* All thirteen [DESI DR2](https://arxiv.org/abs/2503.14738) [distances](sky-bao.dat) and [covariance](sky-cov.dat) from LAW-0332. Upstream [mean](https://github.com/CobayaSampler/bao_data/blob/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [matrix](https://github.com/CobayaSampler/bao_data/blob/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) blobs 8aff444fdb42c0946342aa0011ab287eda097c4c and fd8e5697ab61379b07b52efb781ea6713417a4d9. The archived mean keeps the redshift and value, with types in the header. DV first, DH before DM in the final pair.
* [Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease/tree/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR), files Pantheon+SH0ES.dat and Pantheon+SH0ES_STAT+SYS.cov, Git blobs cce857db0c15e9ce7a0e0ce77452b6ff62af969a and d1a1498154e7ba826df14bdbef35ebcb7f5efba1. Take all 1,590 light curves with zHD > .01 including repeats from 1,701. No Cepheid anchor. [Packing program](sky-pack.py) checks both source SHA-256 values, selects both axes of the covariance, and forms inverse diagonal variance means in 60 bins uniform in log zHD. Use the complete propagated covariance W C Wᵀ including systematic terms. Apply W also to the individual predictions with both zHD and zHEL. Archived [inputs](sky-plus.dat), [covariance](sky-pluscov.dat) and [zero-based row indices](sky-selected.dat).
* As a separate sensitivity check use the 40 original Pantheon bins [data](sky-old.dat) and [covariance](sky-oldcov.dat) from LAW-0331. [Upstream](https://github.com/dscolnic/Pantheon/tree/master/Binned_data) lcparam_DS17f.txt and sys_DS17f.txt blobs 1a9a8865a09ebc5dca570cd2a8965c3747e7f3c0 and 72e60029c45a18e775bbf6b8935d3dab58417c4d. Statistical errors already added in quadrature. The two SN releases overlap. Never combine them.
* Repeat with and without the [Chen et al. Planck 2018 distance priors](https://arxiv.org/abs/1808.05724) as implemented in LAW-0332. Hold physical baryon density .02236 and radiation .0000418 fixed. Use shift 1.7502, acoustic scale 301.471, baryon density .02236, respective errors .0046, .0895 and .00015, correlations .46, −.66, −.33 in upper triangle order. Use fixed z* = 1089.9 and drag redshift 1059.9. Distances and sound horizons in c/H0 units. This compressed constant-vacuum prior is extrapolated to the alternatives. The analysis lacks a full spectrum likelihood, perturbations, neutrino modeling and self-consistent recombination.

## What is integrated out

On a flat background compare a constant, a supplied constant plus noise, and $w(a)=w_0+w_a(1-a)$. Fit matter fraction and h, and profile a single additive SN offset. For the third model multiply today's dark energy density by $a^{-3(1+w_0+w_a)}\exp[3w_a(a-1)]$. For the second add $A B[q(z)]$ to $E^2=(H/H_0)^2$, with B a unit Brownian motion and $q=V(0)/V(z)-1$. The past-cone four-volume uses LAW-0331's fixed .30 matter and .70 vacuum reference, irrespective of fitted densities. This conditional process has zero fluctuation today. Its late contribution stops abruptly above z=2.4 by assumption. It perturbs the CMB comoving distance through the low-redshift part, but neither sound horizon.

For each redshift use the derivative $-1/(2E^3)$ of the inverse expansion rate. Differentiate the trapezoidal distance integral and all observation maps to obtain J. The perturbed covariance is

$$C_A=C_{obs}+A^2J[\min(q_i,q_j)]J^T.$$

Reverse cumulative sums of J times square-root q increments form a factor of this transfer covariance. This integrates all paths exactly **for the linear discretized model**, including cross-survey correlations. The deviance is the profiled quadratic plus $\log\det C_A-\log\det C_{obs}$. The offset is profiled after the integration. This is a new restricted model, distinct from the nonlinear forward history in LAW-0332. The latter's failed high-amplitude pure benchmark remains closed. There is no new bound on the nonlinear process.

## Results

All rows include DESI. Compare scores only within a block. The noise model ties the constant in raw deviance and loses two points after penalty. The final row uses the optional unbinned run after scoring. Cold density here is simply Ωm h² minus the fixed baryon density.

|SN data|Planck|Ωm, constant|h, constant|Constant and noise deviance|Ωm, smooth|w0, wa|Smooth deviance|Smooth gain after 2k|
|---|---|---:|---:|---:|---:|---|---:|---:|
|Pantheon|No|.29701|.68817|49.583|.29043|−.991, +.154|49.187|−3.605|
|Pantheon|Yes|.30319|.68399|56.210|.30392|−.925, −.381|52.075|.135|
|Pantheon+ bins|No|.30181|.68855|74.926|.30029|−.913, −.064|72.074|−1.149|
|Pantheon+ bins|Yes|.30404|.68339|80.937|.31185|−.856, −.533|74.825|2.112|
|Pantheon+ unbinned|Yes|.30441|.68314|1422.107|.31190|−.849, −.563|1413.525|4.582|

The binned Pantheon+ Planck cold density moves from .11964 to .12077 with a smooth mean and stays .11964 with noise. The observations do not identify new dark matter. All absolute scales and the light cone are supplied. An underlying metric remains viable.

Changing 300 to 600 base intervals plus observed nodes changes optimized deviances by less than .003. Directional finite differences agree within 1e−8 in the reported fits, and the original Pantheon control checks the direct min-covariance multiplication. A post-score amplitude scan refitting Ωm and h gives a deviance increase of 2.55 at A=.01 and 12.09 at A=.07 with binned Pantheon+ and Planck. Maximum pointwise RMS perturbations relative to E² are .019 and .127. The latter may need nonlinear corrections. A=0 is a variance boundary, the 2k penalty is descriptive, and no significance or global optimization guarantee follows.

## Replay

Run with one BLAS thread. The main fits require only archived data. The optional unbinned check needs the upstream 33 MB covariance. The packing step additionally requires the original magnitude file. Use a fresh working copy for repacking.

~~~bash
export OPENBLAS_NUM_THREADS=1
python sky.py
python sky-pack.py Pantheon+SH0ES.dat Pantheon+SH0ES_STAT+SYS.cov
python sky-full.py Pantheon+SH0ES_STAT+SYS.cov
~~~

The [unbinned check](sky-full.py) bypasses binning and uses all selected covariance entries, a single .01 positive amplitude start plus the boundary, and the finer grid. Its input covariance hash is verified. The compressed offline replay does not regenerate the unbinned check.
