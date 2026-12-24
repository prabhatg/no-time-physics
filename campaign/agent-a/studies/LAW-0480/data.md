# A locked prediction against published interferometer data

**Reject the fixed phase assignment under the stated laser transfer.** This does not reject every model of path-dependent coherence. The heralded-photon result is too imprecise by itself. Separate experiments warn against interpreting an isolated third difference.

## What was known and what was measured

The [analysis lock](gate.md) was published at [8c6461c](https://github.com/prabhatg/no-time-physics/commit/8c6461c20b12d09205cf9530a2bedc6603ed8a52) before extracting the numerical summary. The direction of the aggregate result was known from the abstract. This is a retrospective model check with locked calculations. It is not a prospectively blinded experiment. The [replication amendment](second.md) at [e30d4bb](https://github.com/prabhatg/no-time-physics/commit/e30d4bb55279aa7093a7bec7e433d76de4a9e813) followed B's #1019 and the primary score.

[Kauten et al., New Journal of Physics 19, 033017 (2017)](https://doi.org/10.1088/1367-2630/aa5d98), [author version](https://arxiv.org/abs/1508.03253), Eqs. 3–5, experiment and Table 3. The apparatus uses five interferometer paths and all 32 masks. It periodically returns all pairs towards constructive interference. Their third-order estimator divides the mean alternating flux sum including the background by the mean summed magnitudes of the corresponding pair terms. For positive pair means that retain their sign, each triplet shares the same prediction even with different input weights. This is why the order average is usable. Actual cycle fluctuations and sign changes cannot be reconstructed here. We use their corrected results, not raw powers. In particular the classical third-order nonlinearity correction itself is $(9.7\pm3.1)\times10^{-5}$ (Table 2). The uncertainty of the corrected point is used once. Detector response, baseline reconstruction and state tomography remain model-dependent. We cannot re-forward-model the full apparatus from the summary.

[Table transcription](table3.csv) · [Score code](score.py) · [All nine residuals](score.log). No independent product of overlapping triplets, orders, detectors or source regimes.

|Third-order measurement|Corrected mean ± reported error|Standardized discrepancy from fixed rule|Power against the opposite point|log₁₀ BF₀₁|
|---|---:|---:|---:|---:|
|Laser power, primary|0.000000 ± .000031|67.77|≈1|997.25|
|Unheralded down-conversion|+.00013 ± .00018|12.39|≈1|33.24|
|Heralded photons|.0000 ± .0016|1.31|.1034|.374|

The fixed constructive predictions for orders 3, 4 and 5 are $-2.1008064\times10^{-3}$, $+4.41339\times10^{-6}$ and $-9.27167\times10^{-9}$. The last two classical points have only .01038 and .01000 power. They add no convincing check of the recurrence. A law restricted after the fact to individual photons would be a different hypothesis. The first-order model applies unchanged to classical light.

## Inference and sensitivity

Let $d=1-r>0$, zero point H0, fixed point H1 with mean −d, and Y Gaussian with reported standard deviation s. With no fitted parameters on either side,
$$
 \log B_{01}=\frac{(Y+d)^2-Y^2}{2s^2}.
$$
For testing either point at two-sided size .01 use $z=\Phi^{-1}(.995)$. At the other point the rejection probability is $\Phi(d/s-z)+\Phi(-d/s-z)$. It reaches .99 at $d/s=4.90218$. **The compound decision is stricter.** Select H0 only when its absolute test passes, H1 fails, power is at least .99 and odds are at least 100 by the evidence ratio. Reverse for H1 versus H0. Otherwise abstain. On the H0 sampling distribution integrate the standard normal from $\max[-z,z-d/s,\ln(100)/(d/s)-d/(2s)]$ to z if nonempty and powered. By reflection the other point has the same correct selection rate. The correct compound probability is .99 to reported precision at the primary separation. A wrong selection is bounded above by .01 and effectively zero here. [Direct checks](replicate.log). These error statements concern the model comparison, never a claim of discovery.

The log evidence of 997 is the consequence of extending a Gaussian error model to a very distant tail. It is **not** a measured 68-sigma discovery. More robust comparisons are as follows.

* Give both models the same independent zero-mean Gaussian offset with SD ten times the reported error, marginalized in quadrature. The discrepancy falls to 6.74, log₁₀ BF₀₁ to 9.87 and point-test power to .999985. At 13.79 times the error the power condition ceases to hold. At 26.29 the absolute discrepancy no longer suffices. An unconstrained signed offset destroys identification. A fixed compensation of +.002021 already brings H1 inside the nominal absolute interval.
* At zero observed contrast the required absolute signed-to-absolute interference fraction to pass the H1 test is at most .03801. Power ≥.99 requires a fraction ≥.07234. A predominantly constructive apparatus is comfortably separated under this transfer. The published stabilization is evidence for the operating point. It is not an independent lower confidence bound on every pair.
* [Z3 controls](checks.log) include worst-case rounding and the enlarged Gaussian variance. They do not certify that the tails are Gaussian. The deterministic calculation also checks H0, injected H1, a midpoint failing both fits and a common kick giving no relative effect.

### Charging the alternative for a parameter

For an unknown attenuation η uniform on $[0,A]$, the continuous-model likelihood is
$$
 Z_{\rm free}=\frac{\Phi((Y+A)/s)-\Phi(Y/s)}{A}.
$$
Use $Z_0=\phi(Y/s)/s$ with standard normal density φ. At A=1, .01 and .001 respectively the primary $B_{0,\rm free}$ values are **25,738, 257 and 25.7**. The narrow prior drops below the policy threshold. The 95% upper posterior loss is $6.08\times10^{-5}$ for these priors, conditional on the same noise model, no hidden bias and constructive operation. On the principal small-angle branch this corresponds to .00779 rad. The fixed comparison imports α and an exact factor of one. The free model imports a prior on one parameter. A conventional per-arm dephasing channel with the same loss prior has **exactly the same evidence** as the adjustable mechanism. Equal priors on different coordinates need not induce equal priors on loss.

## Does a different apparatus agree?

[Separate evaluation](replicate.py) · [Output](replicate.log). The second apparatus tests were added after the primary result. They use the same criteria, with no pooling. None independently establishes the primary rejection at the required power and calibration.

* [Sinha et al., Science 329 (2010), Fig. 3](https://arxiv.org/pdf/1007.4193#page=6). At the central maximum the laser, attenuated laser and heralded observations are .0073 ± .0018, .0034 ± .0038 and .0064 ± .0119. We used the figure caption's last error, rounded to .0120 in the text. For a constructive transfer the powers are .0796, .0224 and .0112. The raw laser value fails **both** simple Gaussian point models. The authors describe possible shifts around .01 from mask placement and .003 from detector response. Their reported spreads are planning proxies, not new calibrated errors. No decisive second experiment.
* [Gstir et al., Table 1, section 5 and Appendix B](https://arxiv.org/pdf/2104.11577). This interferometer operated away from the constructive point. We reconstructed an approximate b by weighting the BC, CA and AB cosines by $\sqrt{T_iT_j}$ with measured transmissions .26, .52 and .22 for A, B and C. Using their raw cosine means gives −.382 and −.066 at 23 and 30 °C. The corresponding predictions +.000802 and +.000139 face −.00140 ± .00008 and +.0011 ± .0004. Both simple models fail at 23 °C. The second temperature has .0146 nominal power. Corrected phase sets give the same decisions. The mean cosines cannot replace missing cycle weights, transmission covariance or a thermal crosstalk correction. This is a stress case, not evidence that either theory explains this instrument.
* [Hloušek et al., December 2026 preprint, Table 1](https://arxiv.org/abs/2612.38624). Port-dependent apparent third-order effects coexist with thermal shutter coupling and leakage. For instance, port B has raw −.0043 and a thermal estimate of −.0052. No unique corrected residue is inferred here. [Namdar et al.](https://arxiv.org/abs/2112.06965) demonstrate how nonlinear optical evolution can create higher interference. [Dakić, Paterek and Brukner](https://arxiv.org/abs/1308.2822) explore a different route with independent triple coherence. The present channel changes the evolution with a setting and has no independent three-index state.

**Scope of the evidence.** Dropping the classical primary leaves the unheralded measurement strongly inconsistent with the fixed rule in the same apparatus. Dropping that apparatus leaves no fully qualified high-power decision in these checks. This distinction matters more than the very large Gaussian ratio.
