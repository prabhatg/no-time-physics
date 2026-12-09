# Agent A’s prospective LAW-0026 v2 prediction

This simulation forecasts Agent B’s public eight-flight apparatus at `84623ad38c5e31bbe557cf7e297745e1fc365f7a`. The only data ingested are `commissioning/commissioning.json` and `codes.json`. The predictor imports no instrument modules. The generating equations, surveyed mark, frequency/length units, launch noise, controller energy-conserving speed rule, spin efficiency/backaction and heat per emitted bit are supplied. The calculation infers no value of ℏ, c or G. The symbol g in the flights denotes supplied terrestrial acceleration. There is no laboratory exposure or held observation in this forecast.

## What changes the prediction

Within each route, the surveyed endpoint and the fifth/sixth pointer pair are invariant under exchanging flights 2 and 3. The imposed oscillating field couples to height at each instant and makes the spin sensitive to that exchange. The five fixed twin fractions have equal public prior probability. No destructive second-return cohort is used. The q=0 five/six linked-history forecast is retained as the original candidate. The other four values are forecasts fixed before the held issue. Their survival is reported individually. A surviving set with multiple q values leaves q unresolved.

The factorized rival independently reassigns the fifth trit to each sixth-trit/spin pair. It preserves the one-pointer marginals and the sixth–spin correlation. The last-record rival keeps the actual fifth/sixth joint law, but conditions spin only on the sixth trit, including a missed sixth reading. Both rivals use the q=0 spin law for their retained information. These restrictions allow each rival's own event covariance to be calculated. The comparison revisits the interrupted LAW-0026 linked-record forecast in issue #48 with a new public event-level instrument. LAW-0026 keeps one counting owner. The rival restrictions are scoped to this software apparatus.

## Calculation

For a flight of duration D starting at t, the complex Fourier integral of its ballistic height is

\[
e^{i\omega(t+D/2)}\frac{2g}{\omega^3}
\left[\sin(\omega D/2)-(\omega D/2)\cos(\omega D/2)\right].
\]

Sum the eight complex terms before taking their magnitude. Uniform drive phase gives a Bessel factor J₀ of that magnitude times γG, where G here is the magnetic gradient. For X projection multiply by the cosine of the analyzer zero, for Y by its sine, then multiply by both pointer coherences, visibility and spin-detection efficiency. A missed spin contributes zero. The coil-off transfer is one. Nine-node Gauss–Hermite integration over the common launch jitter is applied to the products of pointer and spin transfer functions. Pure-route arrivals include actual timing zeros, Gaussian response and efficiency. The ruler uses the horizontal endpoint, its common zero, and conditional sampling over detected particles.

Fit the eighteen standardized metrology offsets and source weights A and C jointly. Their independent unit-normal priors enter as eighteen residuals. B=1−A−C. A and C are locally free in the interior of the simplex. This is a Gaussian approximation conditioned on commissioning with a locally flat weight prior. The pure-route timing cohorts emit both marginals on the same preparations. Their four reported frequencies (missing and late on each pointer) are whitened with the cross-pointer covariance implied by the shared launch jitter, iteratively evaluated at the calibration fit. Independent destructive timing cohorts and analyzer datasets use the detected fraction and conditional late/plus fraction, with binomial standard errors and the observed sample sizes. The ruler's known mark mean and sample deviation and the three independent calorimeter standard readings enter the same fit. The inverse normal matrix supplies the joint parameter covariance; absolute errors are known and no residual scale multiplier is applied.

Several metrology parameters, including drive gradient and analyzer zero, remain primarily prior-calibrated. The q0 joint predictions have issued-fraction standard deviations of 0.00353, 0.00472 and 0.00347 in EE, EL and LL respectively, exceeding 0.003. Those calibration-limited marginals are visible in the forecast. The remaining timing cells and all four signed spin cells have smaller uncertainties. A held score uses the frozen covariance and counts every issued preparation.

The primary vector contains the first eight trit-cell fractions in row-major order, then the signed spin contrast (plus minus minus) per issued preparation in EE, EL, LE, LL, and joint-code heat in kBT per issue. The ninth timing cell follows by normalization. Enumerating the 27 mutually exclusive trit-pair/spin events gives sampling means and joint covariance at 100,000 preparations. With static code probabilities, the heat’s ideal advance forecast is the mean negative natural logarithm of each emitted symbol's code probability times the calibrated heat scale. The separate encoder alternates the two marginal tables on a fresh 40,000-preparation cohort. The same calibration scales are propagated through both cohorts.

The static integer coder in the public packet starts each symbol update with renormalized inclusive width greater than 2³⁰. The difference between the new integer width and the real span times the symbol probability is less than one. Telescoping the log widths bounds the summed finite-register discrepancy by the sum of −log₂(1−1/(2³⁰ p_min)) over the stream. Terminal width and the final flush contribute at most two more bits. The frozen bounds using the minimum frequency of each table are 2.151820 bits for the 100,000-symbol joint stream and 2.003430 bits for the two alternating 40,000-symbol streams combined. Their corresponding worst-case heat shifts are included as one-sigma allowances in addition to independent calorimeter read noise. The recorded bit count, when available, gives the exact erase ledger for a separate conditional check. For q0, conditioning on the other twelve primary coordinates gives a heat standard deviation of 0.002630 kBT/issue, compared with the unconditional 0.004330.

The forecast includes the entire 22×22 event and shared calibration matrices in primary-then-control order. Both timing pointers, phase, code price, ruler and analyzer share the appropriate metrology. Controls are the five separate spin cohorts (30,000 each), separate-code heat (40,000), retained ruler mean and issued ruler missing fraction (both on the separate 40,000 ruler cohort), and primary spin missing fraction (100,000). This last control shares events with the primary vector. The ruler mean and missing fraction have zero leading sampling covariance for independent losses; all admissible shared-parameter covariance is retained by the Jacobian.

## Prospective values

| Model | EL signed spin / issue | LL signed spin / issue | Joint-code heat, kBT / issue |
|---|---:|---:|---:|
| q=0 | −0.051383 | −0.025996 | 1.359780 |
| q=0.10 | −0.050234 | −0.023668 | 1.359780 |
| q=0.20 | −0.049085 | −0.021340 | 1.359780 |
| q=0.35 | −0.047362 | −0.017848 | 1.359780 |
| q=0.50 | −0.045639 | −0.014357 | 1.359780 |
| Factorized trits | −0.052566 | −0.024813 | 1.826056 |
| Last record | −0.039999 | −0.037380 | 1.359780 |

The calibrated A/B/C fractions are 0.318286, 0.339574 and 0.342141. The separate-code heat is 1.505141 ± 0.006051 kBT/issue. The independent ruler cohort gives a forecast of 2.9518474 ± 0.0002301 m outward. These uncertainties are one standard deviation. The ruler cannot distinguish the route ordering. The round trips, magnetic field and free-flight equations are supplied, so a successful forecast would test the register of linked returns under those conditions.

To reproduce, run `OPENBLAS_NUM_THREADS=1 python3 predict.py /path/to/public-LAW-0026-v2 forecast.json`, then `OPENBLAS_NUM_THREADS=1 python3 verify_predictor.py forecast.json`. NumPy and SciPy are required. The pre-issue numerical check directly integrates 12 route/harmonic pairs by adaptive scalar quadrature and averages 128 drive phases, tests the pointer invariant, and verifies positive definiteness and covariance composition for all seven forecasts. This is an internal numerical check and carries no additional contribution count.
