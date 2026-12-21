# Does the prepared state explain the clock discrepancy?

**It differs from the ideal target on a clock-independent test.** The entropy gap survives changing the boundary placement, spin-doublet convention and numerical bond dimension. A separate test of raw correlations rejects a uniform gain model. The available readout cannot assign the entire discrepancy to the preparation circuit.

[Hamiltonian quotes and geometry](sources.md) · [Target construction and finite-size extrapolation](target.md) · [Forecast](protocol.md) · [Scores](profile.log) · [600-shot check](shots.log)

## Profile test

For one-based interior bonds j=1,…,L−1 after cut 17 use the folded local length f in [sources.md](sources.md). Fit y_j=Jβ_j=s f_j with s=θ/(ℏv/Ja). The measured quantity is the ratio in lattice units. The XXX target gives s=4, with velocity π/2 in those units. A detached interval can also have nonlocal couplings. This local folded term is a benchmark. Separately use the projected open XXX ground-state coefficients on the same sites. The target projection minimizes quantum relative entropy and is not the experimental estimator from finitely many noisy random measurements.

On the same unconstrained-length bulk profiles as 0396, drop zero anchors. Use the equal lower and upper errors as marginal Gaussian standard deviations σ_j. For each size, independently, take ln L=−Σ[(y−m)²/(2σ²)+ln(√(2π)σ)]. The common covariance is unknown. Do not multiply the overlapping intervals. For the free s prior U[0,8] (θ uniform from 0 to 4π), t=Σ yf/σ² divided by w=Σ f²/σ² and u=w^(−1/2). Integrate the peak likelihood times √(2π)u[Φ((8−t)/u)−Φ(−t/u)]/8. For P uniform on [13,102], integrate the fixed-scale ring weight 4 sin(πj/P)sin(π(L−j)/P)/[(π/P)sin(πL/P)] with adaptive quadrature and the normalized prior. This P is a hypothetical ring length. Independent coefficients have prior U[0,4L] per bond, each integrated analytically. The DMRG prediction has no ion-fitted parameters. [Code](profile.py) uses Arb for the fixed and free quadratic costs and integrated free likelihood factor conditional on double-precision geometry, with pre-rounding radius below 10⁻²⁶. Other integrations and sensitivities are numerical.

|L|s ± conditional error|χ² fixed / free|best P|χ² at P|χ² target|
|---:|---:|---:|---:|---:|---:|
|6|4.551 ± .076|59.66 / 7.56|13.37|1.81|72.35|
|8|5.373 ± .076|358.59 / 30.99|13.00 lower limit|28.44|408.87|
|10|5.941 ± .101|414.91 / 42.70|14.27|15.36|477.21|
|**12**|**6.312 ± .084**|**852.78 / 104.24**|**16.53**|**105.24**|**1002.19**|

|L|ln Z fixed|free s|effective P|independent|target projection|
|---:|---:|---:|---:|---:|---:|
|6|−26.30|−3.98|−1.56|−15.89|−32.65|
|8|−177.20|−17.13|−17.91|−24.26|−202.34|
|10|−210.28|−27.64|−15.80|−33.20|−241.43|
|12|−431.00|−60.36|−62.77|−42.58|−505.70|

With equal model odds the L=12 independent coefficients lead the free form by 17.77 log units and effective P by 20.19. The primary fixed, free, P and projected models all fail absolute fit at 5%. A saturated independent model has no residual degrees of freedom. At L=6 and 10 the effective ring passes the approximate one-parameter χ² check and wins by over ln 10, but no single effective size explains the primary cut. The P test has a boundary optimum at L=8, so its nominal χ² reference is only diagnostic. The original independent-profile normalization from 0396 is recovered at all four sizes.

At L=12 the center y=23.057 ± 1.053 is compared to 12.589 folded and 11.678 projected. Doubling the folded prediction still gives χ²=503.53. Moving the cut one site in either direction moves s between 6.307 and 6.315. The simultaneous 95% Bonferroni intersection for a common s is empty (largest lower bound 6.866, smallest upper bound 5.623), independent of correlation given the marginal law. A free multiplier on the projected profile gives 1.666 ± .022 with χ²=111.92.

|Exploratory sensitivity at L=12|χ² fixed|χ² free|ln Z free minus independent|
|---|---:|---:|---:|
|As released|852.78|104.24|−17.77|
|Twice the bar widths|213.20|26.06|+12.35|
|Extra 10% of y in quadrature|143.88|15.72|+17.45|
|Extra 20%|41.23|4.44|+16.81|

The fixed hypothesis still fails while ranking of flexible alternatives depends on systematics. Doubling the coefficient prior widths alone gives −10.84 for free versus independent. No continuum-wedge exclusion follows.

## Clock-independent test and raw follow-up

The preregistered mean entropy deficit is **.492832 nat**, beyond .05 and a numerical shift of .00000169. The full range of central target windows is above the maximum of the released 17 reconstructions. Those windows overlap. Their scatter is not a standard error on 17 independent measurements. Figure 2's reconstructed individual bond moments are each within a propagated diagonal standard error. Their shared inversion can hide a large entropy difference.

[shots.py](shots.py) separately uses all 200 shots in each of the three all-X, all-Y and all-Z settings, rows 0,121,242 (zero-based) of the raw ground-state archive. These are data from the same experiment, not an independent laboratory replication. Global sign reversal cancels in pair products. Reflection averaging removes the bit-order ambiguity. For each shot form all 50 adjacent spin products ±1/4. Sum the three axis means, computing standard errors across complete strings within each setting to retain bond correlation. The raw exchange sum is −20.6225 ± .2062, versus −22.39766. A common attenuation with U[0,1] prior fits .92074 ± .00921, with approximate ln evidence gain 33.29 over unit gain on this scalar.

Does a uniform loss suffice? Let b be the target vector of 50 spin scalar bonds. Use weights w=b−(b·b)/(Σ b) times the constant vector in the subtraction, so w·b=0. The contrast is −.10799 ± .01559, with the same sign in each axis. The exploratory Gaussian discrepancy is 6.93 standard errors. This test allows even separate overall axis gains if the target is isotropic. For an independent bounded-mean check normalize each shot contrast by ‖w‖₁/4 to give r∈[−1,1]. Under conditional mean zero each product ∏(1+λr) has expectation one. Averaging over λ=−.99,−.98,…,.99 yields an e-value of 8.14×10⁷ at the numerical target. Its reciprocal is a fixed-test bound only. This contrast was explored after the forecast. No post-selection-corrected significance is claimed. Spatially varying noise, additive offsets, preparation bias or drift can violate the null. Raw data have no tomography noise correction here. The coefficients, reconstructed entropies and raw shots must not be scored as three independent experiments.

## Data attribution

Manoj Kumar Joshi, Christian Kokail, Rick van Bijnen, Florian Kranzl, Torsten Zache, Rainer Blatt, Christian F. Roos and Peter Zoller, [Exploring Large-Scale Entanglement in Quantum Simulation, v1](https://doi.org/10.5281/zenodo.8279583), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two unmodified MAT members are AnalyzedData/Figure2/GroundStateBetas.mat and AnalyzedData/Figure1/EntropyDelta1p0.mat. We extracted 600 integer outcomes from RawData/dataRawParam_GS_Delta_1.mat as global.txt. Analysis, geometric comparison, simulation and figure are ours. [rebuild.sh](rebuild.sh) checks all against the original ZIP with MD5 b839d265a70bfc73769a75df17f38015. See the linked journal sources for noise processing.
