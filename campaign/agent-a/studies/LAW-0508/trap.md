# LAW-0508 · Can the proton trap distinguish a missing record from missed collection?

[Protocol saved before extracting the series](trap-gate.md) · [transcribed inputs and Python](trap.py) · [numerical output](trap.log)

**Verdict.** A detector response is visible in the published NIST series. After extrapolation a common loss of marks at creation is exactly degenerate with a common collection inefficiency in these summaries. One specific process, charge exchange with molecular hydrogen, has too small an effect to explain the discrepancy under the published response model and a 1% per-series contamination scenario.

## Observable and normalization

[Nico et al., PRC 71, 055502 (2005), Tables III, IV, VI and IX](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=103276#page=12) give the trap settings, fits of proton yield per neutron fluence against trap length, beam configurations and calculated detector losses. Thirteen series use two to eight lengths drawn from three through ten central electrodes, detector potentials of magnitude 27.5, 30 or 32.5 kV and nominal gold layers of 20, 40 or 60 μg/cm² or a PIPS detector (coded zero). The script uses one row per published fit and labels combined series by their last number. A constant end effect shifts the length intercept. A multiplicative loss changes the length slope.

For a physical marking probability $q$, an overall efficiency $a$, relative series response $r_i$ and true decay time $\tau$, the expected length slope is proportional to $q a r_i/\tau$. Even with known $\tau$ and $r_i$, rescaling $q$ and inversely rescaling $a$ in the physical domain leaves the predictions unchanged. This assumes common recoil acceptance. A mark that selects momenta could alter the length response if the end fields select the same momenta. Testing that requires a joint trajectory and source simulation or measured conditional efficiencies.

The [2004 preprint, Tables V and VII](https://arxiv.org/pdf/nucl-ex/0411041#page=36) gives 886.6 s. The same series values appear in the journal with a final 886.3 s. The table fit below yields 886.59 s. Replacing just the preprint Table VII corrections by the journal values changes configurations A through D by −0.3, −0.3, −0.4 and −0.2 s, reproducing 886.295 s. This checks consistency without adding any further correction to the published result.

[Yue et al., Table II](https://arxiv.org/pdf/1309.2623#page=4) recalibrated the neutron monitor, adding 1.4 s to the published value and yielding **887.7 ± 2.3 s** from the same proton measurement. Against the [magnetic bottle summary of 877.8 ± 0.3 s](https://cerncourier.com/the-beam-bottle-debate-at-psi/), a pure count deficit would require $1-877.8/887.7=(1.115\pm0.258)\%$, assuming independent errors propagated to first order. This target uses BL1 alone. A multi-experiment average has a different target.

## Prespecified series test

Use $y_i$ from the lost-proton-corrected column of Table IV before the backscatter extrapolation. Dividing the previous column by $1+f_{\rm Lost}/100$ agrees to 0.065 s given printed precision. Use $x_i=f_{\rm Bsc}$ in **percentage points** directly from Table IX. Its printed components have an apparent decimal inconsistency in the Rutherford column, e.g. 0.0660 and 0.004 for series 121 with total 0.664. Using the authors' total reproduces their slope. Treat the quoted statistical errors as independent Gaussians conditional on the detector calculations.

| Fit or diagnostic | Result |
|---|---|
| $y_i=t+b x_i$ | $t=886.59\pm1.20$ s, $b=6.54\pm1.15$ s per point |
| Relative slope $100b/t$ | 0.738, consistent with the published 0.74 |
| Fit quality | $\chi^2=7.67$ for 11 degrees of freedom |
| Improvement over a constant | $\Delta\chi^2=32.60$ for one parameter, nominal $p=1.13\times10^{-8}$ |
| Two-sided size 0.025, 90% power | Detectable slope ≈4.04 s per point |

The constant-only model fails. The authors already identified the need for backscatter extrapolation. This comparison tests a residual detector term and cannot attribute the common normalization to new physics.

Fit eight series at 27.5 and 30 kV and predict the five at 32.5 kV. For training fit matrix $M=(X_T^TV_T^{-1}X_T)^{-1}X_T^TV_T^{-1}$, stack training then held-out rows and use $D=[-X_HM,I]$. Score the joint residual $Dy$ with covariance $DVD^T$. The line gives $Q=4.44$ on five degrees of freedom ($p=0.488$). A constant also passes ($Q=6.58$, $p=0.254$). This voltage split has weak discrimination. These are retrospective checks of a known calibration.

## Sensitivity and limits

- Propagate 5% independent and 7% shared fractional simulation shifts as a sensitivity model motivated by Sec. IV D, using nominal layer as a correlation group. Linearize each lost and backscatter term at 9 s per point. Independent versus perfectly positively correlated shifts of the two terms give $p=2.92\times10^{-6}$ and $1.52\times10^{-5}$ for adding a slope. These modeled covariances do not exhaust possible detector errors.
- Removing the 60 μg/cm² series raises the slope test to $p=0.0295$, above the audit threshold. Allowing each layer its own intercept gives $5.33\pm6.03$ s per point ($p=0.377$). A within-layer slope of about 21.25 s per point would be needed for 90% power. Much of the original leverage comes from comparing different detectors.
- In separate exploratory regressions adding one variable to the line, the estimated mean wavelength coefficient is $84\pm69$ s/nm and the trapping-duration coefficient is $-0.583\pm0.498$ s/ms. A fractional loss proportional to trapping duration accounting for the full BL1 gap at 10 ms predicts a **+4.98 s** change from 5 to 10 ms. Only series 143 used 5 ms. Its beam configuration also differs from the two same-voltage, same-layer 10 ms runs. The sign is unfavorable to this simple storage model, with no clean causal separation.

## Additional test using charge exchange

[Caylor et al., Table 4 and Sec. VI](https://arxiv.org/html/2506.01682v1) ([publication record](https://www.nist.gov/publications/detection-molecular-hydrogen-neutron-beam-lifetime-experiment)) studied time and pulse height. Charge exchange can release a neutral H and leave a trapped H₂⁺ ion. That ion can itself register. The authors found no clear BL1 contamination with a sensitivity of order 1%. Treat 1% as a **scenario ceiling** on each series, without assigning it a confidence level. The box calculation below is an exploratory extension.

For a fraction $f_i$ converted before extraction, constant across lengths in a series, use the tabulated effective proton and molecular efficiencies $\epsilon_{p,i}$ and $\epsilon_{h,i}$. The count ratio relative to pure protons is $1+f_i(\epsilon_{h,i}/\epsilon_{p,i}-1)$. Multiply the observed inverse-rate lifetime by this ratio to undo the effect. Keeping the original weights and backscatter coordinates fixed gives the intercept shift

$$
\Delta t=\sum_i M_{1i} y_i f_i(\epsilon_{h,i}/\epsilon_{p,i}-1)
$$

where $M$ now fits the line to all 13 series and row 1 estimates its intercept. A linear functional reaches its extrema at corners. The code checks all 8,192 corners against a direct signed sum.

| Admixture scenario | Shift in seconds |
|---|---:|
| Uniform 1% | −0.095 |
| Each series independently between 0 and 1% | −0.285 to +0.190 |
| Worst downward shift allowing ±0.05 percentage point rounding of each efficiency | −0.290 |
| Required to close the BL1 gap | −9.9 |

This reproduces the scale of the published worst case. Extrapolating the fixed response mathematically would require at least one series at 34.7% or above to obtain −9.9 s. The extrapolation has no validation at such fractions. Length-dependent exchange, other gases, detector simulation errors and common efficiencies remain separate issues. Neither event-level data nor a full covariance matrix enter this analysis.

**Experimental discriminator.** Alternate the 20 and 60 μg/cm² detector settings of series 121 and 149 at 27.5 kV with matched beam, trapping fields and duration. Switch between baseline and an independently measured increase of one percentage point in H₂⁺ fraction. Calibrate both thresholds and identify ions with a separate time and energy measurement. The table predicts fractional count changes of +0.0050% and −0.1179% respectively. The difference of those normalized changes should be 0.001229, requiring combined standard error below 0.000349 for approximately 90% power at two-sided size 0.025. A gas-independent creation mark cancels. A second, independent measurement of absolute charged-particle production or conditional recoil shape is still necessary to test the mark itself.
