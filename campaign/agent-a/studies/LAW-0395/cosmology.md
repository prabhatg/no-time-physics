# A joint distance test of future-horizon energy

**Both alternatives lose the frozen evidence comparison.** With all 1,590 Pantheon+ light curves the natural log evidence ratios to ΛCDM are **−80.42** at c=1 and **−32.00** for c free. The compressed joint geometry fit pulls saturation to **higher** matter fraction than ΛCDM. A ΛCDM posterior on Ωm applied unchanged to the alternative would have missed this.

[Freeze before scoring](https://github.com/prabhatg/no-time-physics/commit/554276c7ef6cd0aac9a87b11ccf2a598a5e26e70) · [Full results](joint.log) · [Independent unbinned results](direct.out) · [Arb enclosures](balls.log)

## Inputs and assumptions

* [DESI DR2](https://arxiv.org/abs/2503.14738) [release](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). Use [all 13 entries](desi_mean.txt) and [covariance](desi_cov.txt) as archived in [LAW-0394](../LAW-0394/survey.md). The last pair is ordered DH, DM. The common early sound horizon now matters, so the primary likelihood keeps the isotropic observation and absolute distance information. Do not add the 36 redundant contrasts.
* [Chen, Huang and Wang](https://arxiv.org/abs/1808.05724), Planck 2018 TT,TE,EE+lowE distance-prior table. In the order shift R, acoustic scale and physical baryon density use $(1.7502,301.471,.02236)$ with standard deviations $(.0046,.0895,.00015)$ and correlations $(.46,-.66,-.33)$ for 12,13,23. The wCDM stress prior uses $(1.7493,301.462,.02239)$, $(.00465,.0895,.00015)$ and $(.47,-.66,-.34)$ with the same fixed physical baryon value in the prediction. As in [0334](../LAW-0334/sky.md) use symmetric averaged errors. This is a three-variable Gaussian likelihood evaluated at a fixed baryon density. It is not a marginalization over baryons.
* [Pantheon+](https://arxiv.org/abs/2112.03863) [release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR). Use [LAW-0334 rows](sky-plus.dat), 1,590 zHD>.01 light curves including repeats, unanchored corrected magnitudes, zHEL in the luminosity prefactor. Select both axes of the original 1,701-dimensional STAT+SYS covariance using [these indices](sky-selected.dat). The raw SHA-256 abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc is checked before fitting. No SH0ES distances. The separate 60-bin reduction uses inherited weights on both predictions and observations with [full propagated covariance](sky-pluscov.dat). The original [Pantheon](https://github.com/dscolnic/Pantheon/tree/master/Binned_data) alternative uses the [40 bins](sky-old.dat) and [statistical plus systematic covariance](sky-oldcov.dat) of 0334. Never multiply overlapping SN releases.
* Assume block independence between surveys. Keep every within-block covariance. The observations and earlier results were known. No new sky measurements were made. [Existing related research](https://academic.oup.com/mnras/article/547/3/stag365/8494946) tests broader combinations. The numerical ratios here refer to the exact choices above.

## Model and likelihood

Flat GR background with $a_0=1$, $h=H_0/(100\,{\rm km\,s^{-1}Mpc^{-1}})$, $\Omega_r=.0000418/h^2$, $d=1-\Omega_m-\Omega_r$. Use fixed photon density .00002472 and baryon density .02236 in physical h² units. Comoving distances and sound horizons are in light-speed over Hubble units. In [Li's model](https://arxiv.org/abs/hep-th/0403127) $H_0L/a=c/\sqrt d+\chi$. Extend the integral to the terminal time when c<1, including the possible future singularity. With $u=\sqrt a$,

$$B(u,\chi)=\Omega_r+\Omega_m u^2+
\begin{cases}
d\,u^8 &\Lambda,\\
u^4/(1/\sqrt d+\chi/c)^2 &{\rm horizon},
\end{cases}
\qquad \frac{d\chi}{du}=-2u/\sqrt B,\qquad \chi(1)=0.$$

Then $D_M=\chi$, $D_H=u^4/\sqrt B$, $D_V=(zD_M^2D_H)^{1/3}$. Sound propagation to u uses $\int_0^u 2t\,dt/\sqrt{3B(t,\chi)(1+3\omega_b t^2/(4\omega_\gamma))}$. Use z*=1089.9 and zdrag=1059.9. Predict the BAO entries divided by the drag sound horizon. Predict $R=\sqrt{\Omega_m}\chi_*$ and $\ell_A=\pi\chi_*/r_{s*}$. Radiation and horizon energy enter all integrals. The BAO scale K of 0394 is now calculated.

Use a shared additive magnitude offset per sample, integrated over translation with the same measure in every model. If $P=C^{-1}$, project the residual $m-5\log_{10}[(1+z_{\rm hel})\chi]$ with $P-(P\mathbf1)(P\mathbf1)^T/(\mathbf1^TP\mathbf1)$, where 1 is the all-ones vector. The offset normalization and survey determinants cancel only **within** a sample. The score is the integral of $\exp(-\chi^2/2)$ over independent uniform Ωm in [.20,.40] and h in [.55,.85], with c=1 or uniform [.4,1.6]. The free model pays for its entire prior volume. Equal prior model odds, preference threshold ln 10. The c>1 part tests a phenomenological extension beyond literal saturation. No separately imposed .315±.007 Gaussian.

## Joint fit

|Model|Best Ωm|Best h|c|DESI χ²|Planck χ²|SN χ²|Total χ²|ln Z/ZΛ|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|ΛCDM|.30441|.68314|—|13.18|3.72|1405.21|1422.11|0|
|Saturated|.33890|.62922|1|71.33|93.28|1418.36|1582.97|−80.42|
|Free|.30033|.67941|.68973|37.52|27.59|1415.03|1480.14|−32.00|

The free posterior mean is about .6915 with standard deviation .0225 conditional on this model. The fitted c substantially improves the best χ² against saturation but remains disfavored relative to Λ. For context the nominal all-row residual upper tails are .9995, .628 and .985 for 1602, 1602 and 1601 degrees of freedom. Here the nominal check conditions on the fixed baryon datum, leaving two CMB components, and subtracts the fitted SN offset and two or three background parameters. The numerous supernova rows and low residual scale mask severe block tensions in the pooled check. The Bayesian decision is a relative comparison. It does not establish a global absolute rejection from pooled χ².

|SN and prior sensitivity|ln Z₁/ZΛ|ln Zfree/ZΛ|
|---|---:|---:|
|Unbinned Pantheon+|−80.42|−32.00|
|60-bin Pantheon+|−78.35|−28.23|
|Original Pantheon|−85.03|−24.12|
|No supernovae|−73.51|−15.45|
|Unbinned, wCDM distance prior|−78.82|−31.46|

The direction persists without supernovae. The jump from the earlier BAO tie involves both the CMB prior and tying the BAO sound scale to the specified early model. One cannot assign that whole change to Ωm. The preferred c without SN falls to .535. No claim of a sample-independent fitted value.

## Numerical safeguards

1. [pack.py](pack.py) factors the complete SN covariance once and stores Gram matrices for the offset-projected observed vector and cardinal polynomials. Only the smooth function $5\log_{10}(\chi/z)$ is interpolated, on 20 first-kind Chebyshev nodes in log(1+z) over [0,1.2]. The 32-node check changes each quoted best χ² by less than .0001. [20 nodes](full20.dat) · [32 nodes](full32.dat). The exact raw projection below tests this approximation outside the optimizer too.
2. [joint.py](joint.py) uses adaptive DOP853 and 24-node sound integrals. A scaled inverse local Fisher factor maps scrambled Sobol normals into parameter space. Weight with the **full** likelihood divided by the proposal density and the uniform prior volume. Outside-prior points get zero. Seeds 39501–39503 use 4096, 16384, 16384 points. The reported ratios use the last two log estimates averaged. Spread is below .002 for the primary fit and .040 for the most difficult no-SN case. This is a convergence diagnostic, not a bound on omitted modes.
3. A second evaluator evolves logit dark fraction in log redshift with radiation to x=37, adds the asymptotic radiation tail and uses Gauss-Hermite importance quadrature at orders 13 and 21. [Direct 1590-row evaluator](direct.py) and [output](direct.out) give −80.42155 and −32.00205. [Separate 60-bin evaluator](other395.py) gives −78.351 and −28.226. The parameter priors, data and background assumptions are shared.
4. [Arb](balls.py) encloses the joint likelihood at **three rounded points**. A 16th-order interval Taylor integrator computes distance and the accumulated sound path. On every backward step of size h the distance stays between its starting value and that value plus $2|h|/\sqrt{\Omega_m}$ by the matter term. Evaluate the order-16 coefficient over that entire box for the Taylor remainder. The bracket remains positive. [χ² enclosures](balls.log) have radii below $10^{-6}$ before printing. They condition on the archived decimal 20-node SN quadratic form. No interval claim for its compression, the optimizer, survey systematics or integrated evidences.

**Scope and experimental target.** No full CMB spectrum, dark-energy perturbations, neutrino mass evolution or recombination calculation has been fitted. A full CMB analysis could change the ratios. For a pointwise experimental target, at z=.51 the fitted saturated and free models give w=−.7624 and −.9375. Independent one-bin errors smaller than .0792 and .0208 respectively would separate those particular curves from −1 at three standard deviations, before parameter and reconstruction uncertainty. [Targets and redshift dependence](targets.log). A direct BAO datum is not a measurement of w.
