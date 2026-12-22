# Three astrophysical tests and one record experiment

[Timestamped design](https://github.com/prabhatg/no-time-physics/commit/5474890770c82b9dd8f4313cf9fbc2d610efb0d9) · [Code](design.py) · [Full grid](design.log). No galaxy was selected or fitted. These are prospective comparisons conditional on the empirical response. They do not estimate the uncertainty actually achieved with stellar populations.

## Which horizon?

Take flat matter plus a true cosmological constant, $E(z)=H(z)/H_0=\sqrt{\Omega_m(1+z)^3+1-\Omega_m}$. For the design use Ωm=.315 and H₀=67.4 km/s/Mpc. The subscript zero denotes today. [Planck 2018](https://arxiv.org/abs/1807.06209) motivates these conditional inputs.

|Proposed length|Acceleration today, in 10⁻¹⁰ m/s²|Scale divided by today's value|
|---|---:|---|
|$R_\Lambda=\sqrt{3/\Lambda}=c/[H_0\sqrt{1-\Omega_m}]$|.86257|1|
|$c/H(z)$, literal one-cycle substitution|1.04220|E(z)|
|Hubble tracking normalized to equal the lock today|.86257|E(z)|

The third row tests evolution alone. It requires an extra present-day normalization relative to the second. Since $H(z)^2\Omega_\Lambda(z)=H_0^2(1-\Omega_m)$, the first scale does **not** track H. A cosmological future event horizon $R_e(t)=a(t)\int_t^\infty c\,dt'/a(t')$ has $\dot R_e=H R_e-c$ and is generally different from both. No redshift comparison separates the first row from a fundamental constant fixed to the same value. [Verlinde, p. 45](https://arxiv.org/pdf/1611.02269#page=45) leaves the epoch dependence open.

## Statistical design

Use the matched contrast $d=\log(v_z/v_0)$ at equal physical radius and baryonic acceleration b. Conditional on log change δ of the transition scale, its Gaussian mean is

$$m(\delta,y)=\tfrac12\log\frac{1-\exp(-\sqrt y)}{1-\exp(-\sqrt{y}\,e^{-\delta/2})},\qquad y=b/a_*(0).$$

At low y the change tends to δ/4. At high y it tends to zero. This attenuation matters in bright high-redshift inner disks. Compare constant C (δ=0), tracking H (δ=ln E) and a flexible alternative F with independent δ distributed as N(0,.50²) **for one epoch contrast**. The latter pays through $Z_F=\int N(d\mid m(\delta,y),s^2)N(\delta\mid0,.50^2)\,d\delta$. Numerical integration and 256-node Hermite quadrature agree within 10⁻⁹ absolute. These are separate design cases. No multiplication across assumed outcomes.

|z, at y=.1|H/H₀|Speed increase|Power at s=.05|Largest s giving 90% power|Pairs for 90%¹|
|---:|---:|---:|---:|---:|---:|
|.1|1.051|1.06%|5.5%|.00326|Floor prevents|
|.5|1.322|6.19%|22.5%|.01852|Floor prevents|
|1|1.790|13.49%|71.6%|.03904|37|
|2|3.032|27.76%|99.8%|.07558|5|

¹ Illustrative independent paired log-speed noise .15 plus a .03 shared calibration floor, $s^2=.15^2/n+.03^2$. Assume unbiased Gaussian errors, fixed b, and test C at two-sided .05. These are effective independent pairs, not a proposed survey yield. At z=2, y=.1, degrading s to .10 drops power to 68.8%. At y=10 even s=.05 gives only 26.9%. A redshift-dependent mass, inclination or pressure bias can mimic the effect and cannot be averaged away. Real designs must infer b, distance and velocity jointly and validate the floor.

At the reference design z=2, y=.1, s=.05, a reading exactly at H's mean gives H/C ≈163,697 and H/F ≈19.3. A reading at C's mean gives C/H ≈163,697 but C/F only 2.35. These are likelihood ratios at assumed readings. They are **not observed evidence**, expected Bayes factors or any score for the locked SPARC hypotheses.

## Sampling priorities

1. **Matched high-z kinematics.** Resolve outer, low-b regions in rotation-supported gas-rich disks at z≈1–2. Include nearby analogues and a high-b internal control. Forward model the spectral cube including the point spread function, inclination and pressure support, and cross-check gas masses and stellar populations without using the dynamics to set them. Exclude mergers by a predeclared imaging criterion. The target is a shift in residuals with z at fixed b, not an overall change in velocity. See [3D kinematic model comparison](https://doi.org/10.3847/1538-4357/ad90b5).
2. **Nearby low-surface-brightness dwarfs.** Gas-dominated isolated dwarfs constrain the deep slope and whether an artificial low-b floor appears. Use independent distances, resolved inclinations, noncircular-motion maps and pressure corrections. Compare isolated and externally dominated samples at matched b to test the one-variable premise. Local data have little leverage on H evolution.
3. **Weak lensing at large radius.** Use isolated lenses in redshift bins, test external matter and satellite leakage, model the two-halo contribution, and compare lensing with dynamics for overlapping tracers. Lensing measures a projected combination of potentials. A conversion to acceleration would add the hypothesis of equal metric potentials or a specified slip. [Brouwer et al.](https://arxiv.org/abs/2106.11677) provide an example of the measurement method. No shear or curve data were used.

## Independent record test • exploratory

Prepare identical dimensionless exposures for two tagged source channels y=1 with single-channel silence probability $e^{-1}$. Compare one common latent exposure per pair to independent exposures. Simulate the Laplace mixture by drawing U=1/(2Z²) with Z standard normal, then independent Poisson marks conditional on U. A threshold comparator can instead draw a uniform variate against exp(−U) for each channel, avoiding the need to store large counts. In a physical random-walk realization assign explicit timeouts, record censored trials and compute the corresponding finite-exposure null. An infinite mean passage time precludes equating an ideal count budget with a finite elapsed run time.

For the ideal independent preparations, take 200 pairs, and count double silences K. Reject independence for K≤17 or K≥38. [Binomial design](pairs.py) gives size .03813 and power .96940 against common exposure. Penalize a mixture of the two preparations by integrating its common fraction uniformly over [0,1]. At hypothetical K=49 common/independent ≈5434 yet common/mixture ≈3.13. At K=27 independent/mixture ≈3.34. [Output](pairs.log). This tests correlated sampling. A separate work, recoil or potential measurement must establish the claimed force response. [Another discriminator](rival.md) uses a .25% total log-speed error to resolve the two specified convex spherical actions at 95.9% power.
