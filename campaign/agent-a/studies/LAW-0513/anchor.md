# Gate 1 · How far can a shared calibration move the ladder?

[Decision record](gate.md) · [Reproducible arithmetic with source values](anchor.py) · [Numerical record](anchor.log)

**Independent challenge.** I received the frozen hypothesis, known targets and decision rule. The checks use published summaries, without fitting the proposed six-channel model or refitting raw stars. **Proceed only within the stated calibration model.** An error large enough to reproduce the adjusted central split lies outside the specified 95% common-component budget. The data do not identify an arbitrary bias shared by all optical paths. Allow one such unrestricted parameter and stop any claim that the split requires new physics.

## What is measured?

For the adjusted ladder and ladder-independent sound-horizon-free pair let $L=72.30\pm.57$ and $R=69.52\pm.42$ in km/s/Mpc. [The comparison of methods, Appendix C, Eqs. C3–C5](https://arxiv.org/pdf/2601.00650#page=24) uses mean within-category correlations .4 and .15. Table XII varies these. The unadjusted 72.73 and 69.37 are inappropriate for this test. At a fixed redshift–distance shape the required magnitude is

$$
d=5\log_{10}(L/R)=.0851427\ {\rm mag}.
$$

An inferred modulus **too small** by d shortens distances by 3.845% and raises the inferred rate by 3.999%. For a simple two-step route, write the modulus estimate as

$$
\hat\mu_F=\mu_A+(m_{1,H}-m_{1,A})+(m_{2,F}-m_{2,H}),
$$

with geometric anchor A, shared host H, Hubble-flow object F and standardized apparent magnitudes in indicators 1 and 2. A constant zero point per indicator cancels. An anchor error or the sum of *differential* offsets adds directly. Adding $-d$ to every path's net calibration is exactly degenerate in its Hubble mean with increasing the rate by $10^{d/5}$. A drop-one analysis and a two-telescope difference can both remain unchanged.

The [Local Distance Network (LDN), Table 4](https://arxiv.org/pdf/2510.23823#page=22) gives V00 at 73.499 ± .809. The V08, V09 and V13 central shifts are −.990 without Cepheids, +.027 without TRGB/SBF and −.065 without SNe Ia. Removing individual anchor groups gives +.110, −.162 and −.415 for V10, V11 and V12. These variants overlap. V08 also loses calibrator SNe, as its modified comparison V08B illustrates. Agreement among these estimates cannot measure a shift common to every one of them.

## Bound within the published covariance

Write $k=5/\ln 10$. If a modulus estimator has an additive common term C uncorrelated with the remaining error, then $\operatorname{Var}(C)\le\operatorname{Var}(\hat\mu)$. The same follows for any weighted linear combination of readings with unit response to C and a positive semidefinite residual covariance. In a mixture with partial response w, the bound applies to wC. It does not cover a missing covariance component, an unknown deterministic bias or a cancelling anticorrelation with the residual.

The [LDN covariance construction, Eqs. B6 and B7](https://arxiv.org/pdf/2510.23823#page=53) includes common anchor distance, common reference measurement and common host terms. Appendix A.1 uses .032 mag for NGC 4258, .004 statistical and .026 systematic for the LMC, and marginalized parallax offsets and cluster correlations for the Milky Way. Appendix B uses log-rate fitting. Section 6 acknowledges incomplete cross-rung covariance when using supernova intercepts. The network is a useful transfer standard with a different sample from the adjusted aggregate.

| Hypothetical common error allowance | 1σ in mag | 95% half-width in mag |
|---|---:|---:|
| Entire LDN V00 error, $k(.809/73.499)$ | .02390 | .04685 |
| Entire no-flow-maser V15 error | .02480 | .04861 |
| SH0ES combined anchor subtotal | .01520 | .02979 |
| SH0ES actual total, $k(1.04/73.04)$ | .03092 | .06060 |
| Fully aligned geometry and differential anchor–host zero points | .03257 | .06384 |
| Same plus extreme supernova survey calibration stress | .03703 | .07258 |

The 95% threshold for compatibility with the required central shift is **.04344 mag at 1σ**. Starting from the V00 total, an additional independent term of .03627 mag would be needed to reach it. This answers a conditional error-budget question. The table entries overlap and must never be added together.

[SH0ES, Table 7](https://arxiv.org/pdf/2112.04510#page=48) gives the approximate geometric errors 1.2%, 1.0% and 1.5% for LMC, MW and NGC 4258. Anchor-to-host zero points contribute .1%, .1% and 0%. The all-anchor subtotal is .7%. The approximate total 1.35% is slightly smaller than the ratio in [Eq. 10](https://arxiv.org/pdf/2112.04510#page=33), so the table above uses Eq. 10. For the stress, give every geometric and differential photometric term the same sign and unit correlation. For any convex combination of these anchor calibrations the fractional error is bounded by the largest row sum, 1.5%. Then add linearly $.15/73.04$, using the [survey-mix test on p. 46](https://arxiv.org/pdf/2112.04510#page=46) at extreme survey zero-point errors near .1 mag. This is a deliberately enlarged budget tied to that survey mix. It supplies no bound on arbitrary calibration steps between two disjoint samples. The actual global least-squares fit need not be a convex combination.

**How the conclusion can fail.** Assign the full per-anchor subtotals 1.4%, 1.0%, 1.8% including noise and stellar corrections to one perfectly correlated fluctuation with different loadings. The same survey stress then allows a 95% envelope as large as .08535 mag, just enough to reach the target. This requires at least 98.79% weight on NGC 4258 among convex combinations at the rounded table values. It does not describe the joint-anchor fit. If the additive error is identical in all three anchors with independent residuals, its SD cannot exceed the *smallest* individual subtotal, and the corresponding envelope including the survey stress is .05130 mag. These are exploratory sensitivity calculations, not measurements of correlation.

[Riess et al., JWST comparison](https://doi.org/10.3847/2041-8213/ad1ddd) report a mean HST/JWST difference of −.01 ± .03 mag using NGC 4258 and five SN hosts. The maximum absolute endpoint of its simple Gaussian 95% interval is .0688 mag. Their specific distance-dependent crowding rejection cannot be transferred to a geometric error common to both instruments. The shared term cancels from that contrast.

## Statistical meaning and an independent route

For a fixed null mean zero and observed effect x with known Gaussian SE s, the log likelihood relative to a saturated mean is $-x^2/(2s^2)$. The two-sided threshold for .025/64 is 3.54634. At a true effect x the design power is $\Phi(|x|/s-3.54634)+\Phi(-|x|/s-3.54634)$. For 90% power on d one needs SE at most .01764 mag.

* Assigning the full V00 error to a zero-centered common fluctuation gives a density penalty of −6.345 at d relative to zero. An independent calibration experiment with that SE and effect would have .506 power. The gate uses the frozen 95% budget, not a claim of a new independently measured offset.
* For the adjusted data themselves, the published between-group independence convention gives $L-R=2.78\pm.7080$, log likelihood −7.708 for a common rate and .648 design power at that separation. First-order magnitude propagation gives .08514 ± .02157 mag. Varying the *between*-aggregate correlation from −1 to +1 moves that SE from .03024 to .00400. The larger V00 budget is never added to the contrast variance. The adjusted ladder already carries calibration error. The free-offset rival has zero likelihood penalty against the single saturated contrast, at the cost of one nuisance parameter.
* [LDN Table 8](https://arxiv.org/pdf/2510.23823#page=65) gives a direct flow-maser reconstruction 71.77 ± 3.01 with NGC 4258 removed and 2M++ velocities. V15 without flow masers gives 73.633 ± .841. Treating those blocks as independent, their difference on the log scale is .05565 ± .09439 mag. A pure optical bias of .08514 mag is easily accommodated by this contrast, which has only .0041 design power for that effect. Shared flow errors would require a separate covariance model. The direct check cannot itself bound the common error tightly.
* The same inverse-log-variance mixture gives weight .93096 to V15 and recovers 73.503 ± .810 versus V00's 73.499 ± .809. A purely optical offset would need .09146 mag in V15 to move this mixture by d. Under the conditional assumption that *all* of V15 responds like a mean log candle, the six-channel ratio 1.043751 would dilute to 1.040670. This diagnostic concerns V00 only. Neither the adjusted compilation nor the fluctuation-distance component has these established weights and responses. Numerical proximity earns no credit.

The strongest open rival is an unmodeled differential calibration that tracks the hierarchy itself. An independent geometric sample comparing matched sky and redshift bins against an optically calibrated distance with combined SE below .01764 mag would directly test that rival's *net offset*. To attribute it to quantum redistribution one must also test the independently forecast within-host scatter.
