# An independent test of the optical count hypothesis

[Locked forecast](gate.md) · [Transformed measurements and calculation](stellar.py) · [Results](stellar.log)

**Decision.** Independent six-channel gains should add **.46233 mag** of star-to-star scatter. All 70 measured Cepheids together give **.08597 mag**, including the outliers. Even fitting the period law and choosing which 70 of 100 stars to keep cannot plausibly account for this under the stated sampling model. A gain shared by a whole host escapes. Earlier failures of identification still stand. This comparison is a veto on the proposed source statistics, with no discovery credit.

The reviewer received the locked physical model, target publication and test family before opening the stellar data. This analysis used no cosmological scoring code. The gamma-family extension, choice of statistical bound, selection stresses and explicit alternatives below are analytical follow-up to the locked test. The reported sample and its narrow dispersion were already public.

## Observation

In [Riess et al. 2019, §§2–3, Eq. 1 and Table 3](https://arxiv.org/pdf/1903.07603#page=9) the reddening-free index is the F160W magnitude minus .386 times the F555W minus F814W color. A common achromatic gain G on one star multiplies all three fluxes. Its magnitude shift $X=-a\ln G$, $a=2.5/\ln 10$, survives unchanged in that index. This requires a gain fixed over bands and epochs, including phase correction.

I extracted logP and mWH from bytes 37–41 and 82–87 of all 70 rows of the [published electronic Table 2](https://content.cld.iop.org/journals/0004-637X/876/1/85/revision1/apjab1422t2_mrt.txt), in source order. The supplied mWH includes the geometry and count-rate corrections. The code stores pairs of integers, $10^3(\log_{10}(P/\mathrm{day})-1)$ and $10^5(m_H^W+3.26\log_{10}(P/\mathrm{day})-15.898)$, using the published Table 3 line as a numerical origin. It refits the intercept. The individual mean measurement uncertainty is about .030 mag. No measurement variance has been subtracted.

| LMC stars | Fixed slope −3.26, sample SD | Intercept and slope refitted, RMS | Published SD |
|---|---:|---:|---:|
| All 70 | .085967 | .083585 | .086 |
| Remaining 68 after removing OGL0847 and OGL0992 | .075529 | .073841 | .075 |

Table precision, denominators and fitting conventions can affect the final digit. The paper uses 2.7σ clipping. The primary test includes both rejected stars. I take .0865 as a conservative upper threshold on the free-fit RMS, allowing .0005 mag for mWH rounding at fixed tabulated periods. The periods used for the regression can be conditioned on provided their measurements are independent of the hypothesized gain. The 68-star stress uses .0755. Neither test treats the 68 and 70 stars as separate evidence.

## Why the bias forces large fluctuations

For $G\sim\mathrm{Gamma}(r,\mathrm{rate}=r)$ the moment $E[G^t]=r^{-t}\Gamma(r+t)/\Gamma(r)$ implies

$$b(r)=\ln r-\psi(r),\quad E[X]=a b(r),\qquad \mathrm{Var}(X)=a^2\psi_1(r).$$

Six channels give mean .0929844 mag and SD .462329 mag. A geometric anchor with these candle statistics and a perfectly averaged distant sample would raise the log-ladder Hubble estimate by a factor $m=\exp[b(r)/2]=1.043751$. This interpretation requires a geometric anchor distance uninfluenced by the same gain. Surface-brightness distances and mixed flux estimators need their own transfer calculation.

**Extension to all positive shapes.** The following holds even if the six-channel prior is relaxed. The integral for b has integrand $e^{-rt}[1/(1-e^{-t})-1/t]$ on the positive half-line. This follows by differentiating under the integral, using the trigamma sum and matching the limit at infinite r. The trigamma integrand is $t e^{-rt}/(1-e^{-t})$. Since $e^{-t}<1-t+t^2/2$ for positive t, $2b(r)<\psi_1(r)$. Therefore any such gain explaining the entire central shift with distant mean log gain zero requires

$$\mathrm{SD}(X)>2a\sqrt{\ln m}=.429983\ \mathrm{mag}\qquad(m=72.30/69.52).$$

A remaining positive distant dimming in magnitudes would strengthen this population bound. It also holds for mixtures of shapes by conditioning and adding the variance of conditional means. A small fitted sample SD alone is not a population bound. The finite-sample calculation follows.

## A bound permitting refits and deletions

The density of X is maximized at zero with height $M=r^r e^{-r}/[a\Gamma(r)]$. For six channels $M=.8876363$ per magnitude. Condition on arbitrary true stellar offsets, fixed regressors and additive nuisance errors independent of the gain vector. The X values remain independent. This permits correlated additive noise and a common photometric offset. Gain-dependent errors, blending or selection can invalidate it.

Take n retained stars and let U have orthonormal rows spanning the complement of a fixed rank-k fit, $d=n-k$. A residual RMS at most s requires $\|U y\|\le\sqrt n s$ for measured magnitudes y. By Cauchy–Binet the squared determinants of its d-column minors sum to one. Choose one with absolute determinant at least $\binom nk^{-1/2}$, depending only on the design. Condition on the other k gains. The density of the projected vector is at most $M^d\sqrt{\binom nk}$ by the Jacobian. Multiply by the d-ball volume. Allow arbitrary choice of n out of N by summing over subsets. Thus

$$
P(\text{some subset has RMS}\le s)
\le \min\left(1,\binom Nn\sqrt{\binom nk}
\frac{(M s\sqrt{n\pi})^{n-k}}{\Gamma(1+(n-k)/2)}\right).
$$

| Candidate pool N | Retained n | Fit rank k | RMS threshold in mag | Probability upper bound, r=6 |
|---:|---:|---:|---:|---:|
| 70 | 70 | 2 | .0865 | $1.14\times10^{-33}$ |
| 100 | 70 | 2 | .0865 | $3.34\times10^{-8}$ |
| 100 | 70 | 4 | .0865 | $1.71\times10^{-5}$ |
| 100 | 68 | 2 | .0755 | $2.01\times10^{-10}$ |

The rank-four stress permits two separate lines on a fixed split, for example at 10 days. The 100-star, rank-two bound is below the one-tail allocation .025/128. Also $b'(r)=1/r-\psi_1(r)<0$ by the trigamma sum versus its integral. At r=7, b=.073126, less than $2\ln m$ for the adjusted central target. The entire class of **homogeneous** shapes giving at least that shift has r below seven. Since $(\ln M)'=b(r)>0$, using the density cap at seven bounds its 70-of-100 probability by $7.21\times10^{-6}$. This last finite-sample extension does not cover mixtures with arbitrarily high caps.

## Power and alternate explanations

For a fixed completed set under the zero-added-gain alternative, assume ordinary independent Gaussian residuals with SD σ about an exact linear mean. Then $n\,\mathrm{RMS}^2/\sigma^2$ follows chi-square with n−2 degrees of freedom. This assumption is only for the rival and design power. The six-channel null bound uses its actual non-Gaussian law. With the 100-star worst-completion null bound, rejection at .025/128 uses RMS ≤.098272 mag (unrounded threshold in code). Power reaches 90% for σ up to .090081 mag. At .10 mag power is .509 and at .15 mag it is only .000018. For a fixed 70-star sample on both sides, the critical RMS is .232786 mag and the 90% threshold is .213384 mag.

For the binary observation RMS ≤.0865 the log likelihood ratio of six channels to the Gaussian .10 mag rival is at most −14.70 allowing adversarial completion under the null and fixed completion under the rival. At .15 mag it is at most −.84. These are likelihoods of a coarsened event at an observed threshold, with illustrative nuisance choices. They are not likelihoods for the full photometry or posterior odds. An unmodeled selection rule under the rival spoils the power calculation.

* **Initial list.** The authors prioritized longer periods and short slews among the [Macri et al. catalog](https://arxiv.org/abs/1412.1511). They report 100 targets and 70 three-band completions after pointing difficulties. The union bound permits arbitrary losses from those 100. It does not cover unrestricted earlier filtering from the larger ground catalog by period–luminosity residuals, brightness or discoverability. For independent thinning per original star with conditional inclusion at least q for every fixed design and nuisance value, the density cap becomes $M/q$. At q=.90 the 70-of-100 bound becomes .0000431. It crosses the allocated tail near .8802. This q is a sensitivity parameter, not an estimated catalog completeness.
* **Shared fields.** One fixed gain per host acts exactly like an intercept. The code adds a common offset and recovers identical scatter. A shared field can reproduce this narrow relation while shifting an absolute calibration, but the average over stars in a single host then samples only one gain. The predicted mean bias is no longer a precise forecast for that host. Compare independently geometrically calibrated hosts, map angular covariance of residuals and contrast stellar and nonphotometric distances. Gain fluctuations on shorter time scales would also change the effective channel count and dilute the mean bias.
* **Scope.** No unconditional rejection of generic photon redistribution follows. Under the locked independence, transfer and sampling assumptions the six-channel model fails the stellar test even granting a favorable mean Hubble shift.
