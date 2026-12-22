# Independent six-galaxy check • a power ceiling from the mass uncertainty

**No fit.** This calculation uses only the [Genzel et al. 2017, Table 1](https://arxiv.org/pdf/1703.04310#page=5) design information, read from the table and checked against the page image. It never uses the measured circular speeds or inferred dark fractions as outcomes. The table does not give the radial velocity series. Its half-light summary is only **one radius per galaxy**. The paper reports that some galaxies were selected with advance knowledge of falling curves (p. 15). Do not extrapolate this power to a representative galaxy population or multiply by the number of apertures. [Calculation](oracle.py) · [Outputs](oracle.log).

## Inputs and the alternative

Use the prior H-band half-light radii and the prior stellar and total masses. Set the central gas mass to the difference between the latter two. For this stress test all stars and gas trace a thin exponential disk with $x=R/R_d=1.68$ and

$$
g_{\rm bar}=C\frac{G M_{\rm bar}}{R^2},\qquad
C=\frac{x^3}{2}\left[I_0(x/2)K_0(x/2)-I_1(x/2)K_1(x/2)\right]=.625956.
$$

Here $I_n,K_n$ are modified Bessel functions. This is the textbook razor-thin disk approximation. The source paper instead fitted thickness, bulge and a halo. Use C=.5 and 1 as distinct geometric sensitivities, with a second thin-disk calculation at the fitted radii 7.3, 7.4, 4.9, 5.5, 3.3 and 6.0 kpc held fixed. These last abscissae are model-dependent. They are not additional observations. At the prior radii the six central accelerations in units of the locked $a_*$ are 1.23, 6.68, 3.16, 4.68, 15.80, 5.10, in Table 1 order. At fitted radii they become 1.71, 4.25, 3.16, 4.68, 23.22, 5.62.

Use independent Gaussian log errors of .20 dex on the two masses, independent also across galaxies. This convention is motivated by p. 15 of the paper and the task. No published covariance or pointwise uncertainty model is claimed. A common IMF error or common conversion factor can change the answer. For the radius log SD use asinh(quoted uncertainty/central radius) so the lognormal central ±1 normal-unit interval has the quoted half-width. All three nominal values serve as medians. $a_*=cH_0\sqrt{.685}/(2\pi)$, $k=H(z)/H_0=\sqrt{.315(1+z)^3+.685}$ and $y=g_{\rm bar}/a_*$. Conditional on the inputs, the speed for scale factor k is

$$
V_k^2=R a_* F_k(y),\qquad F_k(y)=\frac{y}{1-\exp(-\sqrt{y/k})}.
$$

Compare H at k with C at 1 using the same calibrations. The information calculation below needs only one-particle kinematics. It does not require that the disk rule extend to a conservative gravitational theory in three dimensions.

## Assumption granting the observer extra information

Give the reader the exact true radius, the exact log stellar-to-gas contrast, and a noiseless pressure-corrected circular speed. This is an **oracle experiment**. It bounds the information in a single-speed observation derived from that speed by any common noise or projection channel independent of the remaining mass uncertainty. An additional photometric or spectroscopic measurement of absolute baryonic mass, a second resolved radius, or pressure carrying independent information about the latent mass need not obey this bound.

Write the stellar and gas log-mass fluctuations as $s(u+v),s(u-v)$ respectively, where u,v are independent standard normal and $s=.2\ln(10)/\sqrt2$. Knowing v leaves the common mass coordinate u hidden. For known radius and v write $y=y_0\exp(su)$. For a synthetic draw under H compute $y_C$ from $F_1(y_C)=F_k(y)$. This inversion is unique since

$$
\beta_k=\frac{d\ln F_k}{d\ln y}=1-\frac{\sqrt{y/k}}{2[\exp(\sqrt{y/k})-1]}>1/2.
$$

Under C the same speed would require $u_C=u+\delta$, $\delta=\ln(y_C/y)/s$. Change variables from u to log velocity. The log density ratio H/C is

$$
u\delta+\delta^2/2+\ln\left(\frac{\beta_1(y_C)}{\beta_k(y)}\right).
$$

Its expectation over u, v and the radius variable is the predictive KL divergence. No observed-speed residual is formed. Sum over six independent galaxies. For any test with null rejection probability at most .05 and power $P>.05$, coarsening to the binary accept/reject event cannot increase KL. Thus

$$
D(H\|C)\ \ge\ P\ln(P/.05)+(1-P)\ln[(1-P)/.95].
$$

This follows from the log-sum inequality separately on the rejection and acceptance sets. The right side increases with P and requires 2.37621 nats at 90%. The Gaussian quadrature at orders 18 and 26 agrees within $10^{-6}$ for the three prior-radius cases. The inequality is analytic, the KL inputs numerical.

|One-radius design|All-six KL, nats|Upper bound on size-.05 power|Illustrative tangent power|
|---|---:|---:|---:|
|Thin, H-band prior|1.563|71.6%|21.8%|
|Half-mass spherical, H-band prior|1.973|81.5%|26.6%|
|Point mass, H-band prior|.902|52.4%|14.2%|
|Thin, fitted radius sensitivity|1.388|67.0%|22.8%|

**Conclusion for these six single-radius summaries:** even granting all six rather than a held-out half, the observer with added information falls short of the gate under the specified priors. This result alone does not decide a larger sample.

## Pressure sensitivity

Table 1 and Methods p. 12 give $V_c^2=V_{\rm rot}^2+3.36\sigma_0^2 R/R_{1/2}$ for the constant-dispersion self-gravitating exponential prescription. Table 1 circular speeds are already corrected. The Methods p. 11 report a 1.5 error multiplier and final floors of 5 km/s in line-of-sight velocity and 10 km/s in dispersion. These floors refer to measurements, not necessarily errors on a fitted disk parameter. As a design scenario at the half-light radius, let $f=3.36\sigma_0^2/V_1^2$ use the table's fitted dispersion and the predicted central speed from C, with inclination i and angular error in radians. Independent first-order kinematic variance of log corrected speed is

$$
s_{\rm kin}^2=\frac{1-f}{V_1^2}\frac{5^2}{\sin^2 i}
 +(1-f)^2\cot^2 i\,s_i^2
 +\left(\frac{3.36\sigma_0\,10}{V_1^2}\right)^2.
$$

Add the joint quadrature variance of log predicted speed over both masses and radius. For the thin prior-radius case the six resulting log errors are .136, .206, .155, .384, .316 and .192. Combine central log-speed gaps using the diagonal inverse variances and the two-sided Gaussian 5% gate. This tangent calculation is illustrative, especially at 25°±12° inclination where linear propagation is fragile. Using the fitted dispersion as a planning scale introduces dependence on the dynamical model. The oracle bound above does not use it.
