# Can exchange-order boundaries replace dark energy?

**No for this fixed hypothesis.** The walk supplies two update orders. Supplement it by static comoving domains of opposite orders, with one fixed positive energy cost per physical interface area unit, isotropic averaging and no bulk vacuum component. In an expanding three-dimensional box the number of such units grows as $a^2$, so $\rho_X\propto a^{-1}$ and $p_X=-dE/dV=-2\rho_X/3$. In the usual $w(a)=w_0+(1-a)w_a$ plane this fixes $(-2/3,0)$, compared with $(-1,0)$. It differs from [LAW-0389](../LAW-0389/README.md) and [everpresent Λ](https://arxiv.org/abs/astro-ph/0209274), which use stochastic spacetime volume. The new endpoint is the familiar [frozen wall model](https://arxiv.org/abs/astro-ph/0402529). [Network simulations](https://arxiv.org/abs/0807.4442) already caution against assuming pinning.

**Derivation gate.** No boundary tension, domain density, expansion law, or freezing mechanism follows from K. The interface between opposite orders could have zero cost, or moving domains could coarsen. We stop the claim of a microscopic cosmology here. The following is a separate falsification of the additional fixed assumptions under ordinary flat GR, after granting a smooth effective background and ignoring defect anisotropy. No dark-energy function was optimized. Flatness fixes the product of tension and present area density. If each face of area $\ell^2$ costs $\hbar c/\ell$, matching $\rho_X=3\Omega_X H_0^2c^2/(8\pi G)$ requires a characteristic separation $\sigma/\rho_X$ where $\sigma=\hbar c/\ell^3$. At $\ell^2=4\pi\ell_P^2$ this is $2(c/H_0)^2/(3\Omega_X\ell)$, enormously larger than the Hubble radius. Homogeneous averaging would itself be untenable at that cost.

## Inputs and comparison

Reuse the [LAW-0395 data reduction](../LAW-0395/cosmology.md). The [input hashes](inputs.sha256) cover [13 DESI DR2 means](desi_mean.txt), [their covariance](desi_cov.txt), and two sufficient-statistic matrices for the same 1,590 unanchored Pantheon+ light curves with intercept projected out, at [20](full20.dat) and [32](full32.dat) interpolation nodes. The two matrices test numerical convergence. Never multiply them. [DESI](https://arxiv.org/abs/2503.14738) tests much broader evolving models. [Pantheon+](https://arxiv.org/abs/2112.03863) and [Planck distance priors](https://arxiv.org/abs/1808.05724) enter as separate blocks. The Planck compression uses shift, acoustic angle and baryon density with the archived covariance. As in 0395, use fixed $\omega_b=.02236$, $\omega_\gamma=.00002472$, $\Omega_r=.0000418/h^2$, $z_*=1089.9$, $z_d=1059.9$. This is an approximate geometry test with no CMB spectra or defect perturbation fit.

Let $f$ denote the fraction of the flatness remainder in boundaries. Only 0 and 1 are model points. For $u=\sqrt a$ the comoving distance in units of $c/H_0$ is the integral from u to one of

$$
\frac{2u\,du}{\sqrt{\Omega_r+\Omega_m u^2+(1-\Omega_m-\Omega_r)[(1-f)u^8+fu^6]}} .
$$

Sound horizons integrate from zero with the photon-baryon sound speed. Use independent normalized uniform priors on $\Omega_m\in[.2,.4]$, $h\in[.55,.85]$. [Program](cosmos.py) minimizes the full whitened residual, integrates by scrambled Sobol importance sampling with the Jacobian and prior volume, and compares normalized log evidences with shared likelihood constants dropped. [All scores](cosmos.log).

|Joint geometry|ΛCDM|Frozen boundaries|
|---|---:|---:|
|Best matter fraction|.30441|.37223|
|CMB distance χ²|3.71|83.51|
|BAO χ²|13.18|102.96|
|SN χ²|1405.21|1481.88|
|Total χ²|1422.11|1668.35|
|Posterior H₀, km/s/Mpc|68.312 ± .241|60.151 ± .148|

The log Bayes factor favoring Λ is **123.2183**. The two runs differ by under .00001 in log ratio with effective sample fractions above .82. This rejects the frozen endpoint under the declared assumptions. It does not imply that all evolving dark energy fails. More flexible fits, updated samples and systematic choices matter, as in [recent DESI combinations](https://arxiv.org/abs/2609.10567).

**Checks.** An initial integration omitted u in the measure and failed the evidence-repeat tolerance with both fits on the lower boundary. Restoring the Jacobian reproduces the previous independent ODE result $\chi^2=1422.10749$ for Λ. Refining quadrature from 48 to 80 nodes and the SN interpolation from 20 to 32 changes each minimum's evaluated χ² by less than .0001. Switching to the wCDM distance prior gives 1421.76 vs 1665.09. The CMB-only wall fit hits the upper matter prior. Expanding it to .5 changes the CMB-only log ratio from 12.12 to **.13** while leaving the joint log ratio at 123.22. No strong CMB-only claim survives.

## Separate diagnostic readings

* [SH0ES](https://arxiv.org/abs/2112.04510) reports $73.04\pm1.04$. Against the joint H₀ predictions the quadrature discrepancies are 4.43 and 12.27 standard deviations respectively. Against CMB distances alone the primary means are 67.48 and 59.10, the wider-prior wall mean 58.07. For CMB-only posteriors, averaging the Gaussian ladder likelihood gives log predictive ratio about 77.2 for Λ under primary priors. This is a tail-sensitive diagnostic. Do not multiply it into the primary survey evidence, especially given shared supernova information and cosmology-dependent reductions.
* To isolate smooth growth, hold $\Omega_m=.315,h=.674$ and the initial growing mode fixed at $a=.01$. Evolve $D''+(2+d\ln H/d\ln a)D'-3\Omega_m(a)D/2=0$ in log a. Normalize Λ to [Planck](https://arxiv.org/pdf/1807.06209) $S_8=.832\pm.013$. The growth ratio .88229 gives .7341 for walls. Starting at .005 gives .7340. Compared with [DES Y6 wCDM](https://arxiv.org/abs/2601.14559) $.782^{+.021}_{-.020}$, Gaussianized to .0205, pulls are +2.06 and −2.04. The predictive log ratio Λ/wall is −.0725. No meaningful selection. This does not recompute the lensing likelihood, transfer function or fit-consistent $S_8$. The normalization, background and neglect of wall perturbations are explicit assumptions.
* Cheapest discriminator is this public-data reanalysis with zero incremental hardware cost. Project the derivative of the whitened residual with respect to f off the two nuisance tangents at the Λ fit. The local information is 427.45, corresponding to $\sigma_f=.04837$. For a preassigned positive direction, size .01 and power .99 require $2\Phi^{-1}(.99)\sigma_f=.2250$ in a linear Gaussian forecast. No large-signal extrapolation is needed since both endpoints were integrated. This diagnostic introduces no extra fitted parameter.

A fixed-spacetime history with this same expansion and standard rulers produces the same redshifts, matter growth and clock records. Neither time nor distance emergence gains evidence here.
