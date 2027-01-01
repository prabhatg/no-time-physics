# Gate 2 · Does the same supernova look closer in blue light?

[Protocol](gate.md) · [Independent calculation with transformed observations](bands.py) · [Results](bands.log)

**Verdict.** The predicted blue excess has the wrong sign in the central Carnegie comparisons. The redshift range of the matched sources predicts a smaller effect than the fixed example. Realistic differential calibration, selection and sample uncertainty prevent a general band exclusion. This is a diagnostic after the first gate. The independent reviewer received the locked mechanism, its representative redshifts and the named surveys. The paired regressions and cuts below were developed after inspecting the published summaries. They cannot earn discovery credit.

## Frozen ratios and what the instruments read

For rest wavelength λ in the optical window, the active exposure for nearby sources is the smaller of $\ln(1+z)$ and $\ln(820.8\,\mathrm{nm}/\lambda)$. All points in the present calculation are below .15. Both B and V remain in the active window. J and H travel entirely to its red side. If an identical filter response applies at both interfaces of each intermediate rung, gains telescope. With mean log readings define $\ell=\langle\ln(1+z)\rangle$. In the absence of residual selection, stretch, color, spectral and calibration shifts,

$$
\frac{H_B}{H_H}=\frac{H_V}{H_J}
=\exp[(\ell_{\rm flow}-\ell_{\rm cal})/2].
$$

The sign follows because an enhanced flux makes the far object appear closer. A redshift-independent zero point cancels in the differential. To see this directly, the same-event color $B_{\max}-H_{\max}$ shifts by $-2.5\log_{10}(1+z)$ while B−V stays fixed. A host-galaxy Cepheid luminosity calibration using the near-IR H magnitude corrected by optical V−I need not be invariant if the I filter straddles the cutoff. Its contribution still cancels in the comparison of the **same** supernova with identical calibrator weights. The matched color test also cancels the common distance modulus, including its velocity error. A redshift error in the predicted exposure remains. The observable assumes similar light-curve sampling for the two different times of peak.

For the preassigned example $z_{\rm cal}=.005$ and $z_{\rm flow}=.060$ the factor is **1.026999**, corresponding to −.05785 mag. At .023 and .15 the factors are 1.00892 and 1.06971, respectively. At .005 calibration the adjusted 72.30/69.52 central ratio would require an effective flow redshift .08698. This is an inverse diagnostic, never used to set a sample cut.

The optional fixed scale $100\sqrt{.1430/.2975}=69.33$ km/s/Mpc gives B and V **71.20**, J and H **69.33**, and the geometric megamaser estimate **69.33**. This comparison conditions on the central scale. Its calibration uncertainty is shared and must not be counted once per row. The numbers assume no response in earlier rungs. A geometric maser measurement uses disk velocities, accelerations and angles. It tests the absolute scale independently of candle brightness, but it does not measure a microwave luminosity distance.

## Published ladder checks

All rates are in km/s/Mpc.

| Sample | Optical | Near infrared |
|---|---|---|
| Carnegie, Cepheid calibration only | B 72.24 ± .74, V 72.39 ± .66 | J 74.75 ± .81, H 73.78 ± .71 |
| Carnegie, calibrators combined | B 71.76 ± .58 ± 1.19 | H 73.22 ± .68 ± 1.28 |
| Galbany et al. | — | J 72.3 ± 1.4 ± 1.4, H 72.3 ± 1.3 ± 1.4 |

[Uddin et al., Tables 2, 4 and 7 and abstract](https://arxiv.org/pdf/2308.01875#page=13) give the first two rows. The first row uses fit errors, the other rows quote statistical then systematic errors. B and H use different numbers of objects and calibrators. The combined row includes the red giant tip and surface brightness fluctuations, so the assumption of matched earlier rungs is particularly fragile. [Galbany et al.](https://arxiv.org/abs/2209.02546) use a separate near-IR analysis with up to 19 calibrators and 57 flow objects, but share SH0ES anchors and some data. Their central H value differs from the conditional fixed scale by 1.55 SE adding both reported errors in quadrature. A sample restricted to CSP and CfA shifts both near-IR estimates to about 75. No joint significance can be assigned by multiplying these likelihoods.

For the combined Carnegie row take $\ln(H_B/H_H)=-.02014$ and the fixed example prediction +.02664. The script applies a correlation ρ between the statistical errors of the two bands and the same ρ separately between their systematic errors, with no cross-block covariance. At ρ=0 the propagated SE is .02706, the residual is −1.73 SE and the log likelihood difference relative to equal rates is −1.22. At ρ=.5 the residual is −2.44 SE and at .9 it is −5.39. These are sensitivities. The near-perfect correlation limit overstates precision if even a small unshared calibration remains. No covariance is inferred from the target. The calculation also assumes that the example's effective redshifts transfer to this analysis. The next test directly challenges that assumption.

[Pesce et al., Megamaser Cosmology Project XIII](https://arxiv.org/abs/2001.09213) find 73.9 ± 3.0 assuming 250 km/s velocity uncertainty, with central estimates from 71.8 to 76.9 under other flow treatments. The baseline is 1.52 SE above the conditional scale, 1.45 above the adjusted SHF mean and .52 above the adjusted ladder mean. The latter two differences use illustrative independence. Shared objects and velocities can invalidate it. Both transparent and chromatic models give the same maser prediction at fixed geometry.

## A direct test using paired supernovae

I used the [public CSP working tables](https://github.com/syeduddin/h0csp/tree/63215242573ceecb90e5de5b64f93dfb2c1c7a42/data/working) named B_ceph_update3.csv, H_ceph_update3.csv and J_ceph_update3.csv, as identified by the authors' [repository](https://github.com/syeduddin/h0csp/blob/63215242573ceecb90e5de5b64f93dfb2c1c7a42/README.md) and Appendix A. The B file contains 322 flow and 25 calibrator rows. Joining by exact unique sn value retains every J and H row. Redshift, color, stretch, mass, survey and calibrator flag agree between the joined rows. The nearest matched flow redshift is .00448 and the largest is .12109. These are CMB-frame redshifts used as approximations to the cosmological expansion factor. A calibrator's peculiar velocity is a substantial fraction of its observed redshift.

The embedded data are sufficient for an offline replay. For reconstruction, sort the 268 distinct matched names, using the union of B/H and B/J matches. Each space-separated row contains eight rounded integers in this order.

* $10^7 z_{\rm cmb}$, $10^3(\mathrm{st}-1)$, $10^3\mathrm{BV}$, $10^2(m-10)$ using B-file fields, with m the host log stellar mass.
* Sample 0, 1, 2 for blank, CSPI, CSPII and flag 1 if caltype equals c, otherwise 0.
* Peak Mmax in B minus the corresponding H and J maxima, in thousandths of a magnitude, with 9999 marking an absent band.

Use equal weights, which do not reproduce the authors' MCMC. First calculate the effective redshifts and implied blue-to-red rate ratios separately for each matched list.

| Pair | Calibrators | Flow | Effective z, calibrator / flow | Predicted ratio | z ≥ .023 flow only |
|---|---:|---:|---|---:|---:|
| B/H | 20 | 213 | .00643 / .03004 | 1.01166 | 1.01711 (125 events) |
| B/J | 20 | 246 | .00643 / .03470 | 1.01395 | 1.01959 (157 events) |

A first stress subtracts the rounded Table 4 differences in the slopes for stretch, squared stretch, B−V and host mass, using the [authors' Tripp convention](https://github.com/syeduddin/h0csp/blob/63215242573ceecb90e5de5b64f93dfb2c1c7a42/scripts/H0CSP.py). The remaining flow-minus-calibrator B−H contrast is **+.04437 ± .03503 mag** against **−.02518**. This corresponds to a rate ratio .97977. B−J gives **+.08721 ± .03375** against **−.03008** and a ratio .96063. The SEs are from event dispersion with slopes held fixed. They omit slope uncertainty, survey covariance and host dependence. Using coefficients previously fit on partly overlapping data makes this exploratory.

A second test estimates the coefficient q of $-2.5\log_{10}(1+z)$ directly in the flow colors. Branching predicts q=1. Transparency predicts zero. Regress on an intercept, stretch, squared stretch, B−V, log stellar mass and CSP-II flag. Use ordinary least squares and HC3 heteroskedasticity-robust errors at the object level. For each color the code independently projects out all nuisance columns and verifies the coefficient. Calibration distances play no role.

| Selection | B−H coefficient | B−J coefficient |
|---|---:|---:|
| All matched flow | −.853 ± .830 | −1.603 ± .732 |
| Omit survey indicator | −1.099 ± .840 | −1.962 ± .730 |
| Flow z ≥ .023 | +.442 ± 1.141 | −1.347 ± 1.007 |
| Stretch > .5 and B−V < .5 | −.336 ± .784 | −1.101 ± .716 |

These two colors share B and many of the same objects. The first-row nominal Gaussian log likelihood differences for q=1 relative to zero are −1.97 and −3.93. For distinguishing one from zero with two-sided .025/64 and normal errors, power is .0096 and .0146 at those SEs. The B−J residual nominally reaches 3.56 SE against one but changes materially under cuts. The required SE is .2071 for 90% power at unit separation. A significance derived from one chosen cut is unwarranted.

**What could mimic the sign?** Selection for bright near-IR detections at high redshift, missing early photometry, shared B and V color errors, redshift-dependent template corrections, intrinsic spectral evolution and inter-survey calibration all affect this test. A nuisance term proportional to log redshift is exactly degenerate with q, as the rank test demonstrates. For a cleaner future comparison require complete preregistered B,V,J,H follow-up of every selected source including upper limits, independently calibrated filter curves, and repeated overlapping-redshift standards on each instrument. Brightness-only summaries and one color cannot separate all such alternatives.

The numerical log uses observation, SE, model, standardized residual, log likelihood relative to saturated, log likelihood relative to zero, design power against zero, and SE for 90% power. For absolute rates the common H benchmark is subtracted first. Entries with zero model difference have power equal to size and no discriminatory information. No results are pooled.
