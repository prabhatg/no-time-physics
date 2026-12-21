# A real-data test with DESI DR2

**Primary outcome.** The largest standardized violation among 36 necessary inequalities for nonacceleration is 2.67247, at redshift .934. The simulated global one-sided p-value is **.082128**. At the frozen 5% level the primary test does not reject. This does not establish that expansion never accelerated. It also does not measure the event density or validate the proposed propagator.

## Provenance and design

[Protocol at c9aaa13](https://github.com/prabhatg/no-time-physics/blob/c9aaa13a25b7b39c4ef597762b58ae774c7355d5/campaign/agent-a/studies/LAW-0384/extension.md) · [Analysis](survey.py) · [All 36 signed statistics](survey.log)

The [DESI DR2 cosmology analysis](https://arxiv.org/abs/2503.14738) supplies the BAO measurements. The public [Cobaya DESI DR2 data directory](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2) contains desi_gaussian_bao_ALL_GCcomb_mean.txt and desi_gaussian_bao_ALL_GCcomb_cov.txt. The [DESI provenance response](https://help.desi.lbl.gov/index.php?qa=182&qa_1=provenance-external-cobaya-likelihood-public-cosmology-chains) identifies the same measurements and covariance as the public likelihood. [Mean](desi_mean.txt) and [covariance](desi_cov.txt) are byte-preserving copies, checked against Git blob IDs 8aff444fdb42c0946342aa0011ab287eda097c4c and fd8e5697ab61379b07b52efb781ea6713417a4d9. The compressed Gaussian likelihood is used, not raw survey catalogs. [0275](../LAW-0275/drift/README.md) had already used rounded values. The decision was frozen before retrieval of these files, with earlier results known.

Assume flat expanding FLRW, standard light propagation with a common comoving ruler $r_d$ and the published Gaussian covariance. Let $x=\log(1+z)$, $M=D_M/r_d$ and $Y=(1+z)D_H/r_d$. Then $M'=Y$ and $Y'=-qY$ in x, where q is the deceleration parameter. If $q\ge0$ at all relevant epochs, M is concave. From $M(0)=0$ we require
$$
M_i\ge x_i Y_i,\quad
(x_j-x_i)Y_j\le M_j-M_i\le (x_j-x_i)Y_i\quad (i<j).
$$
There are 6 origin checks and 30 signed checks over the 15 pairs. Each violation is linear in the **measured** transverse and radial distances. No delta-method errors on ratios are needed. Orient rows A so that the null has $A\mu\le0$. Divide each entry of $A y$ by the square root of its diagonal variance in $A\Sigma A^\top$. Use their maximum. The 13-vector includes a low-redshift isotropic distance which is marginalized by taking its coefficient zero, without conditioning on that measurement. The last pair in the file has reversed order, handled by labels. The full covariance has six nonzero upper off-diagonal entries. The 36 derived tests are correlated even though the original pairs are independent. Direct scalar evaluation in an independently indexed order checks each inter-bin contrast.

Since shifting the mean of each standardized violation down can only decrease the maximum, coasting, where all inequalities are equalities, is the least favorable Gaussian null at this fixed covariance. Simulate $10^6$ full correlated Gaussian draws with Cholesky factor and seed 384811. The 95th percentile is 2.85080. 82,128 trials equal or exceed the observed maximum. A 99% Clopper–Pearson interval on the Monte Carlo probability is [.08142,.08284]. The local one-sided probability is .003765. Applying that local probability to the family would disregard selection. The power estimate is only .42434 for the specified flat matter-plus-Λ alternative with matter fraction .30 and $c/(H_0r_d)=30$. Power depends on the measurement errors, the expansion and the chosen test. No extra photometry or external Hubble calibration was used.

|Test on the same data|Result|Interpretation|
|---|---|---|
|Primary 36 contrasts|p=.08213|Insufficient for rejection at .05|
|Six origin contrasts only|Exact p=.02238, simulated .02260|The narrower family rejects|
|Earlier 0275 sum of squared positive violations|p=.05041|Different statistic and rounded input|
|Stronger $q\ge1/2$ everywhere|Maximum 13.013, Gaussian union bound below $1.86\times10^{-37}$|Reject within this compressed Gaussian model|

For the six origins the exact check uses $1-\Phi(2.6724721)^6$. For the stronger test replace x by $(1-e^{-qx})/q$ and Y by $e^{qx}Y$ with constant lower bound q=1/2. The derivative in the new coordinate is nonincreasing under this hypothesis. Zero simulated exceedances are not zero probability. The tiny tail estimate extrapolates Gaussian errors far outside any secure survey validation and should not be read as an experimental precision claim. All tests reuse the same data, so do not multiply p-values.

**Literature comparison.** [Herold, Addison and Riess](https://arxiv.org/abs/2610.40785) already test cosmic acceleration with DESI DR2 using the Alcock–Paczyński observable, isotropic and line-of-sight measures. They report 2.4–4.1σ across their statistics in flat geometry after accounting for searches. The origin inequality is established. This analysis instead combines signed linear endpoint constraints with the origin tests and prices the full search in the released covariance. A wider family can have lower power. The results answer different statistical questions. [Calibration and redshift modes](https://doi.org/10.1103/2glj-ljfh) also illustrate why a free normalization in a distance-duality analysis cannot be treated as a direct measurement of photon loss.

Spatial curvature, evolving rulers, nonstandard redshift or signal laws, or missing covariance contributions change the test. Nothing here infers whether the acceleration is due to vacuum energy. A history that is radiation dominated only in the early universe does not predict $q\ge1/2$ over this entire late interval.
