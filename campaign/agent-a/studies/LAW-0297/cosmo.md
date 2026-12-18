# Does fluctuating Λ fit the same three distance probes?

**Numerical result for the [frozen conditional test](cosmo-plan.md).** The selected stochastic model can almost match a constant Λ at its optimum. The history prior assigns very little probability to the region that does so. Only $(2.393\pm0.017)\times10^{-5}$ of draws pass the joint screen. The ratio of integrated likelihoods, stochastic over constant, is $(6.104\pm0.024)\times10^{-4}$. Both pre-computation predictions survived. The errors are sampling errors only. The score is conditional on an imposed early cosmology and eight compressed measurements.

## Model and assumptions

The causal-set motivation in [Ahmed, Dodelson, Greene and Sorkin](https://arxiv.org/abs/astro-ph/0209274) relates count fluctuations to vacuum fluctuations. If N is Poisson with mean V in Planck units, its rms fluctuation is $\sqrt V$. Independent zero-mean action increments of unit variance would likewise give rms action $\sqrt V$ and hence rms action density $1/\sqrt V$. In a horizon volume scaling as $H^{-4}$ this scales as $H^2$. The action increments and their normalization require independent physics. Count statistics alone do not determine them.

Here we test a **three-knot, late-time version** of the phenomenological Gaussian process in [Das, Nasiri and Yazdi, Eqs. 2.5–2.6](https://arxiv.org/abs/2307.13743). Use a flat homogeneous metric, redshift coordinate $t=\ln(1+z)$ and physical densities $\omega_m=.143$, $\omega_r=.0000418$. Write $M(t)=\omega_m e^{3t}+\omega_r e^{4t}$, $h=H_0/100$, and $F=H/100$ with H in km/s/Mpc. Supply $h\sim U(.55,.85)$ to both models.

* Constant Λ gives $F^2=M(t)+h^2-M(0)$.
* For stochastic Λ let $K(t,t')=\exp[-\mu(t-t')^2/2]$ with $\mu=3$. Use $T=(0,.5,1)$ and $K(T,T)=LL^\intercal$. Set $u_0=\operatorname{atanh}(1-M(0)/h^2)$ and draw $u_1,u_2$ independently from standard normals. For $t\le1$ set $X(t)=K(t,T)L^{-\intercal}u$ and $F^2=M(t)/(1-\tanh X(t))$. This gives the conditional Gaussian knot law and its mean interpolation. For $t>1$ hold $F^2-M$ at its last value, so this model avoids a freely fluctuating early component.

The construction allows negative effective vacuum density. It describes a background expansion. To keep separately conserved matter and radiation, its effective component would need pressure $p_X=-\rho_X+\partial_t\rho_X/3$ in energy-density units, including the change of derivative at the matching point. A time-varying pure vacuum stress with separately conserved matter would violate covariant conservation. No perturbation dynamics, generalized causal-set action, or derivation of expansion from counts is supplied. Durations and distances both use the prescribed FLRW metric. A fundamental metric realization is allowed.

## Compressed measurements

Use $\chi^2$ from three independent Gaussian blocks. With $D_M=(c/100)\int_0^z dz'/F(z')$ and $D_H=c/(100F)$ in Mpc, the tests are as follows.

* **Supernovae.** Use six $h/F(z)$ values at $z=.07,.20,.35,.55,.90,1.50$ with the full rounded correlation matrix from [Riess et al., Table 6](https://arxiv.org/pdf/1710.00844#page=8). The correlated inverse rates have approximately Gaussian errors. Their smooth interpolation assumption can bias tests of rapidly varying histories.
* **BAO.** Use only the DESI DR2 BGS measurement $[zD_M^2D_H]^{1/3}/r_d=7.942\pm.075$ at $z=.295$ from [DESI DR2 II, Table IV](https://doi.org/10.1103/tr6y-kpc6). No galaxy or Lyα bins are double counted.
* **CMB.** Use $100r_*/D_M(z_*)=1.04109\pm.00030$ with $r_*=144.39$ Mpc, $r_d=147.05$ Mpc and $z_*=1089.95$ from [Planck 2018 VI, Eq. 9 and Table 2, TT,TE,EE+lowE](https://arxiv.org/pdf/1807.06209). Treat the scales as fixed calibrations. The same survey informs those scales and the angle, so this compresses and conditions on related information and drops their joint calibration covariance. Other early parameters are held fixed as well. The quoted sampling errors exclude these potentially important systematics.

## Scoring and controls

A passing prior draw has $\chi^2\le15.5073$ for all eight elements or $\chi^2_{\rm SN}\le12.5916$ for the six supernova elements alone. These are the respective 95% Gaussian prediction ellipsoids at a *fixed draw*. They do not supply post-fit p-values. A draw comprises h and any history variables. No seed is re-optimized or removed from the denominator. This is a different criterion from the seed-by-seed best-fit comparisons in [Das et al., Eq. 4.10](https://arxiv.org/abs/2307.13743).

For both models evaluate $Z=\int \exp(-\chi^2/2)\,d\pi$. The same Gaussian data normalization cancels in the ratio. Use equal model prior odds. The reported ratio uses normalized history priors, without an additional complexity penalty. In a separate parameter ledger h is shared. If fitted as independent parameters, the two history coordinates add 4 to a $2p$ score. The process amplitude, kernel width and late-time matching prescription are imposed. Choosing them after observing the score would need a larger comparison.

| Numerical diagnostic | Constant Λ | Late stochastic Λ |
|---|---:|---:|
| Local minimum χ², SN + BAO + CMB | 6.196 + 2.309 + .054 | 8.392 + .069 + .0003 |
| Total local minimum | 8.559 | 8.460 |
| Unweighted SN pass count / 131072 | 62282 | 2457 |
| Unweighted joint pass count / 131072 | 2310 | 3 |
| Joint prior pass probability, importance estimate | .017457 ± .000032 | .000023931 ± .00000017 |
| Z, common normalization omitted | .00011478 ± .00000018 | .00000007006 ± .00000000026 |

[Code](cosmo.py) and [replay log](cosmo.log) give the exact inputs, seeds and numerical controls. The direct prior sample supplies a low-precision check on rare histories. For the main estimate draw eight independent batches of 4096 samples from a multivariate Student distribution with six degrees of freedom centered on the posterior mode and scale matrix $1.2^2(J^\intercal J)^{-1}$ from the whitened residuals including the normal priors. Multiply by the exact prior-to-proposal density ratio, assigning zero weight outside the h prior. Estimate standard errors across batches. Likelihood-weight effective sample counts are approximately 29524 and 25492. Direct scalar quadrature for the reference gives $Z=.000115001$ and fraction .0174642. Doubling Gauss nodes from 18 to 36 per redshift interval reproduces the displayed baseline ratio. The numerical tests cannot exclude missed isolated modes or compression bias.

At $\mu=1$ the ratio rises to .00426, while at $\mu=9$ it falls to $.000000589$. No $\mu=9$ importance sample hit the ellipsoid. That zero supplies no proof of an impossible fit. Doubling only the angular error gives .000581 at $\mu=3$. This large kernel sensitivity precludes interpreting the ratio as evidence against discreteness in general.

**Do evolving dark-energy hints help?** DESI DR2 reported varying preferences for smooth evolving dark energy across combinations of datasets. That possibility motivates the test. The selected stochastic histories can improve BAO locally, but lose supernova agreement at the joint optimum and occupy a small prior volume. This one-bin calculation cannot evaluate the full DESI preference. The stronger next check would vary the early calibration jointly, include all available redshift bins and their covariance, evolve perturbations consistently and compare a common survey-level likelihood against both constant Λ and smooth evolution. No statement here replaces a full CMB spectrum comparison.
