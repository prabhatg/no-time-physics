# A scale-free consequence of signed event accumulation

[Protocol extension](extension.md) · [Survey scores](cone.log) · [Today and power](joint.log) · [Scale calculation](pivot.log) · [Earlier comparator replay](importance.log)

![Two competing requirements for the same fluctuation amplitude](tests.svg)

## From marks to a test across redshift

The conserved fixed-volume model predicts a constant integration term. For a separate extension, take independent zero-mean signed action marks of variance $\sigma_S^2$, one per event at rate $\ell^{-4}$. Translate total action divided by past four-volume into energy density. Its standard deviation scales as $\sigma_S/(\ell^2\sqrt{V})$ or $\sigma_S/(\ell^4\sqrt{\mathbb EN})$. Multiply by $8\pi G$ for a geometrical Λ. The sign of a realization is random. Neither the sign nor $\sigma_S$ follows from the Einstein coefficient. Compare [Ahmed, Dodelson, Greene and Sorkin](https://arxiv.org/abs/astro-ph/0209274) and [Zwane, Afshordi and Sorkin](https://arxiv.org/abs/1703.06265).

Use the **fixed reference geometry** for the counting kernel. For $x=\log(1+z)$, $E_f^2=.315e^{3x}+.685$, define

$$
v(x)=H_0^4 V(x)=\frac{4\pi}{3}\int_x^\infty
\frac{e^{-3s}ds}{E_f(s)}
\left(\int_x^s\frac{e^u du}{E_f(u)}\right)^3,\qquad
\alpha=\frac{8\pi G\sigma_S}{3\ell^2\sqrt{v(0)}}.
$$

The numerical upper endpoint 20 neglects an exponentially small tail in this idealized matter history. $v(0)=.12308034$. For an observer at one comoving position the past cones are nested. Divide by present critical density and call the resulting random density D. In the joint Gaussian limit it has covariance $\alpha^2\min(b_i,b_j)$ with $b_i=v(0)/v(x_i)$. To see this, the shared action variance is proportional to the smaller volume, and both volumes appear in the denominator. Thus D is Brownian motion in *inverse* cone volume. Holding $D_0=.685$ fixes the first value. All subsequent increments are independent normals of variance $\alpha^2\Delta b$. In particular the first rms is $.957116\alpha$ for eight bins. This is a shape prediction even though the amplitude is free.

For each path use $E^2=.315e^{3x}+D(x)$ with linear interpolation of D in x on [0,1.25]. Its conserved homogeneous effective pressure in the same units is $-D+D'/3$. This extension adds a stochastic stress and a smoothing convention. Pure vacuum would force $D'=0$. The prescription is inspired by Model 1. It lacks its self-consistent volume feedback, predicts no perturbations, need not satisfy energy conditions and has discontinuous pressure at knots. Cones from distinct source locations are represented by one spatially homogeneous history. These are material limitations. A causal microscopic pressure law remains missing.

## Two uses of today's observation

**Frozen comparison.** Condition all models on the same present density, and compare the shapes only. Use [the 0350 compression](../LAW-0350/data.md), with its [original construction and hashes](../LAW-0348/cosmology.md), [Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease/tree/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) 1,590 light curves at zHD>.01 and [DESI DR2](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2) 13 BAO components. Use the supplied full covariances within each survey, zero cross covariance, a profiled magnitude offset and positive profiled BAO scale. The latter is 29.92074 for the reference. $D_M H_0/c=\int_0^z dz'/E$, $D_H H_0/c=1/E$, $D_V^3=zD_M^2D_H$. Evaluate radial H directly at each BAO redshift. Check positivity throughout each interval at the analytic minimum of exponential plus linear function. Invalid histories contribute zero without rescaling the survivors.

Use $-2\log\langle\exp[-(\chi^2-\chi^2_f)/2]\rangle+2\Delta k$, where k counts additional varied history parameters. This is a descriptive integrated profile score, not a posterior odds ratio. Field content costs appear separately in [the ledger](review.md). With the same late matter content the two choices of induced G have identical distance predictions. Treat the exact supersymmetric choice as a coefficient test. A universe with massless superpartners in equilibrium does not have the assumed background. No collider or early-universe likelihood is assigned.

|Model at the common conditioning|Loss vs reference, 8 intervals|16 intervals|
|---|---:|---:|
|Flat ΛCDM, free G, χ²=1403.769+14.154|0|0|
|Conserved fixed-volume gravity, either spectrum|0|0|
|Signed events, equal prior on seven α, SM + 3|2.868|2.693|
|Same, exact MSSM response and same expansion assumptions|2.868|2.693|
|Signed events at α=.02, including search charge|−.632|−.848|
|α=.05|2.552|2.519|
|α=.10|8.074|9.490|
|α=.20|16.033|20.462|
|α=.40|25.763|34.913|
|α=.685|33.961|48.007|
|α=1|39.886|57.925|
|Earlier bounded Model 2 best of nine, α=.8, μ=1, charged two|13.902|Separate smooth basis|

For a preselected amplitude deduct 2 from its row. The prior mixture includes one conservative charge for the varied amplitude. Its relative profile likelihood before the charge is .64801 at eight intervals. Even the best grid point has a small descriptive gain. No evidence of a fluctuating term established. The Model 2 amplitude is in atanh dark fraction, with a different meaning.

**Exploratory challenge.** If the process must also explain today with zero mean, .02 requires a 34.25σ realization. At .1 it is 6.85σ. Making .685 typical within two σ requires $\alpha\ge.3425$. No tested value both clears that screen and keeps the eight-bin penalty below 6. This statement is about the tested points. A free nonzero mean can fit today with arbitrarily small fluctuations, restoring the cosmological input. [joint.py](joint.py) reports the log density of today relative to its optimum as a diagnostic. It is not an independent cosmological likelihood.

There is also a way to remove the unknown normalization algebraically. Before conditioning,

$$
U_i=\frac{D_i-D_{i-1}}{D_0\sqrt{\Delta b_i}}=\frac{Z_i}{Z_0}
$$

for independent standard normals Z. These ratios have a multivariate Student distribution with one degree of freedom. Their denominator is **shared**. Marginally each coordinate has a standard Cauchy law. This unconditional identity is independent of G, density and mark scale. After fixing today's numerical value the same distribution requires a new choice. Using a scale prior $d\alpha/\alpha$ and that single nonzero observation gives $\alpha=.685/|Z_0|$ in distribution. This posterior is proper. It is an exploratory replacement for the discrete prior. It supplies no normalized evidence for observing today. [pivot.py](pivot.py) integrates the forecast with the resulting common denominator, using four Gaussian proposals and the full multivariate t density. The raw losses are **23.94 and 29.45** for 8 and 16 intervals at resolution 128. Charging one extra scale would add two. Relative to the shape-only result, the explanation of the present level is the critical issue.

## Precision, power and remaining tests

[cone.py](cone.py) uses eight independently scrambled Sobol sets of 2,048 draws per cell. Fit a Gaussian proposal with a least-squares center and inflated inverse Gauss–Newton covariance, include the exact prior to proposal ratio. The t calculation uses 4,096 draws per replicate with equally weighted proposals. Standard errors and approximate t intervals refer to replicate scatter only. The minimum grid effective sample size exceeds 1,140. At .685 the eight-bin 95% numerical range is 33.954–33.968. Refining the survey resolution from 64 to 128 changes χ² by up to .040 for leading samples there, and the t loss by .0134. Changing the physical interpolation to 16 bins has much larger effects. These intervals exclude no physical nuisance parameters. See [raw results](cone.log) for all intervals, valid fractions and error diagnostics.

For a power diagnostic whiten the BAO vector, project off the fixed reference shape and compare its squared norm to the 95% quantile of χ² with 12 degrees of freedom. The noncentrality on a valid path is the squared projected model mean at the reference scale, evaluated with independent prior draws. Power conditional on validity is 26.4%, 78.4%, 96.7% at .02, .05, .10, and above 99.9% at .685. The observed 14.154 gives reference p=.291. A separate lower-tail check under .10 gives .00994 at this fixed scale. Very small tails are poorly sampled. This design measures power to detect disagreement with a fixed shape. It does not authorize a general exclusion of fluctuating dark energy. Low power at small amplitude is particularly relevant. No background-parameter search or fresh held-out observation is claimed.

A direct discriminator is the covariance of successive reconstructed $E^2-\Omega_m(1+z)^3$ increments divided by $\sqrt{\Delta b}$. The model requires equal variance and zero off-diagonal covariance after propagating measurement covariance and fixing the matter and ruler calibrations. Smooth bounded models predict correlated increments. More bins, a measured transfer from the action to pressure and a joint early-to-late expansion fit would test the assumptions behind this comparison.
