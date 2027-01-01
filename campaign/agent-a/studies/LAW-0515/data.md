# Spectrum test and uncertainty

The [SDSS protocol](gate.md) could not run. [First](https://github.com/prabhatg/no-time-physics/actions/runs/53199688016) and [second](https://github.com/prabhatg/no-time-physics/actions/runs/53200023028) attempts both stopped at the plate list. No spectrum was opened in either run. Retain [the code](fetch.py) for that unscored proposal. The [predeclared substitution](desi.md) uses [DESI DR1](https://data.desi.lbl.gov/doc/releases/dr1/) main survey, iron reduction, [public coadds and redshifts](https://data.desi.lbl.gov/doc/access/) starting at the documented example HEALPix 23040. These are modified aggregate results. See [license and attribution](NOTICE.md).

## Estimator

Keep every galaxy-class row with ZWARN=0, align by target ID and require valid Z-arm pixels. This conditions on survey selection and redshift success. It is not a complete spatial sample. Fit the intercept and slope separately on each side with unweighted valid pixels. Extrapolate by 60 Å from the nominal window centers, require at least 20 pixels per side. Sum intercepts in each bin without weighting by measurement errors or dividing by an individual red flux. For positive smooth source spectra and multiplicative response constant per side and shared across populations,

    d = ln(B_high/R_high) − ln(B_low/R_low)
    d_pred = ln[Σ_high (1+z)R / Σ_high R] − ln[Σ_low (1+z)R / Σ_low R].

The hard lower prediction ln(1.56/1.33) depends only on the bin cuts and positivity of true red fluxes. The estimated d_pred is a diagnostic sharing observed red flux. The floor is the more conservative test. Differential curvature across the gap, line contamination, noise in the denominator of a stack and different sky residuals can bias the estimator. Independent slopes fit exactly for a locally linear spectrum. Without extrapolation a power-law slope difference about 10.91 could shift the window contrast by the entire floor. That is not a bound on real stellar features. No external dust law or telluric correction was fitted beyond the survey products.

Assume independent equal-variance Gaussian region contrasts for a two-sided Student interval, with equal region weights. Estimate power under true zero using the noncentral t distribution at the observed standard deviation. This plug-in calculation does not control shared survey biases. Even and odd offsets have disjoint sky indices, not guaranteed independent sky conditions or exposures. A common calibration term cancels in the ideal contrast. A population-specific jump does not. Area and redshift selection limit any population generalization.

For lines use columns for the two unit-area log-Gaussians, Hα when appropriate and affine baseline, weighted by released inverse variance. Keep both signed fluxes and their covariance from the normal inverse. For summed short and long flux A,B with covariance entries V,C,W, compare candidate ratio r through

    pull = (B−r A)/sqrt(W+r²V−2rC).

This profiles a free signed amplitude in a bivariate Gaussian likelihood. Within-pixel noise correlations across wavelengths, variation of fitted profiles, shared sky errors and astrophysical dispersion are not included in these pulls. Use them as diagnostics only. Nominal oxygen and nitrogen references are 2.98 and 3.049. The power proxy uses the fitted transparent amplitude and the separation between projected means at size .01. Same-side controls have identical predictions. Finite-width and dipole stresses are in [law.log](law.log). They cannot restore exact vertex matching to a finite survey. No ratio was discarded for a weak line. [Synthetic checks](inject.py) recover a negative weak amplitude, cancel a 30% common response jump and unequal slopes, and give the same contrast .1873977 for gain, red absorption and an imposed population shift. These are software checks only.

## Rebuild

Use Python 3.11+, Astropy, NumPy and curl with access to the public archive. Run **OPENBLAS_NUM_THREADS=1 python3 -B desi.py > raw.log** in this directory, then extract lines starting with RECORD, dropping that prefix. The recorded regions and SHA-256 inputs are in [sources.log](sources.log). The aggregates in [plates.jsonl](plates.jsonl) are sufficient for [score.py](score.py). The only change to the shared pixel fit after its online run moves the Astropy import inside the SDSS reader so the offline test needs fewer packages.

Each record contains legacy primary label, index offset, sky pixel, five counts (classified, eligible low, eligible high, line candidates, fitted lines), two continuum groups and four line edges. Each continuum group stores retained count then sums of z, blue intercept, blue scaled slope, blue raw mean, red intercept, red scaled slope, red raw mean and red intercept times 1+z. Each edge stores retained count then sums A,B,V,C,W. Wavelengths are Å and slopes use 60 Å as one unit. DESI flux density units are 10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹. Line fluxes are integrated over Å. Group sums are rounded to eight decimals. REPEAT counts galaxy target IDs occurring more than once within a region.

## Extrapolation stress test

The windows avoid the intended doublet neighborhoods, but not all stellar and nebular lines. In particular Hβ (4862.683 Å) can land at 8208 Å around z=.688, inside the higher bin. A feature can also enter either sideband. With uniform sampling of offsets d from 30 to 90 Å the fitted intercept is a weighted average with weight 1−60(d−60)/300. At the inner edge this is 7, at the outer edge −5. A narrow feature near the inner edge with an observed equivalent width of only 1.5 Å averaged over the stack changes the extrapolated intercept by up to about 7×1.5/60=.175 of a flat baseline. This is sensitivity, not evidence for such a feature in these data. The raw means have weight one but retain slopes. Masking additional lines after seeing a result would require a fresh validation sample.

## Results from [the DESI job](https://github.com/prabhatg/no-time-physics/actions/runs/53200360830)

Of twelve specified regions, eleven supplied both programs. The bright redshift file for 23049 was unavailable (timeout and mirror HTTP 404). It is omitted per plan. The online run recorded hashes for 44 source files. The transfer includes 10,803 galaxy rows with 123 repeated target IDs counted as excess rows within regions, before the redshift cuts. All 1,054 eligible low and 340 high continuum rows met the pixel requirements. These are observations, not a count of unique galaxies. The analysis averages over regions, keeping repeated observations in their region. Counts and full scores are in [score.log](score.log).

|Subset|Regions|Low / high rows|Mean log step ± SE|Two-sided 99% interval|Mean conditional target|p at .159507|Plug-in power|
|---|---:|---:|---:|---:|---:|---:|---:|
|Development|6|561 / 201|−.01621 ± .04162|[−.18402, .15161]|.27571|.00831|.510|
|Validation|5|493 / 139|−.01301 ± .02121|[−.11066, .08463]|.26375|.00124|.950|

The validation interval corresponds to −10.48% through +8.83%, below the minimum +17.29%. Transparent propagation is compatible. Development agrees in direction. The result passes the predeclared conditional rejection test for the moving-edge model. The common relative spectrum predicted by complementary absorption fails the same test. This comparison never distinguishes those two causes.

**Robustness limit.** Omitting any one validation region moves the point estimate between −.02498 and .00372. Simple raw-window means give −.01469 ± .01339. An adverse common population bias of .07488 in log contrast suffices to bring the upper validation endpoint to the minimum forecast. No independent bound that tight has been established. The regions are contiguous. Shared spectrographs, exposures or sky residuals can induce correlations. The Student calculation uses only four residual degrees of freedom. As an exploratory distribution-free check, even five out of five below the prediction gives just 1/32 one-sided under an independent fair-sign null. The 1% verdict depends on the stated error model. It is not a model-independent exclusion.

All 56 line candidates passed the masks and linear-fit rank cuts. In validation, the four edge counts are 5, 10, 16, 3. At the first oxygen edge the weak sum is 1.79 ± 1.50. At the last it is −.90 ± 1.17. Logging that flux is undefined. Retain it. The conditional step pulls for the two straddling edges are +.54 and +1.57, versus −.10 and −2.02 under transparency. Approximate step rejection power under the fitted null is just .027 for the first edge and .845 for the third. No complete line test. Pooled diagnostics in the log are not extra validation. The clean analytical contrast still needs measured endpoint matching, atmosphere and dust control.
