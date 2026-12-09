# LAW-0023 · Neutral-charm mixing interference across four daughter-state regions

**Retrospective comparison of published laboratory measurements.** Complete removal of interference predicted zero in all four normalized decay-time slopes. The published correlations give χ² **177.27** for that forecast (four coordinates, 99% cutoff **13.28**). Zero survived the individual 99% check in bin 4. The transferred **central values** from an independent mixing final state and charm-threshold strong phases also missed the target-only ellipse, at χ² **19.10**. Including the registered uncertainty in the external calibrations left the coherent model compatible with the data under the stated sensitivity test.

| Daughter phase-space bin | External central forecast | LHCb fitted coefficient | Observed minus predicted |
|---|---:|---:|---:|
| 1 | −3.710 | −4.160 ± 0.789 | −0.450 |
| 2 | −5.131 | −5.720 ± 0.832 | −0.589 |
| 3 | −4.423 | −3.010 ± 0.805 | +1.413 |
| 4 | +1.299 | +0.510 ± 0.921 | −0.789 |

Entries are κy′ in units of 10⁻³ and ± gives a marginal standard uncertainty. The wrong-sign/right-sign yield derivative carries an additional factor −r in each bin. The strong positive correlations in the fitted observations matter for both target-only tests. The data come from one published nine-parameter fit to ten decay-time bins across four regions. We retained the statistical and systematic four-by-four covariance blocks separately. Aggregate fitted coefficients do not supply an issued-trial denominator or the events lost by selection. Two PDF engines recovered the same four measurements and error matrices. [Measurements and extraction provenance](measurement.json) · [Executable extraction](extract.py) · [Target publication](https://doi.org/10.1007/JHEP12(2025)153)

![Held fitted slopes, zero interference and independent external forecast](figure.svg)

## Calibration uncertainty and remaining explanations

The external central forecast uses the four threshold-measured coherences and phase differences, plus x and y measured in a different decay mode. The largest residual occurs in bin 3. The full observed vector lies inside even the one-width Cartesian product of nonlinear calibration ranges, so the minimum distance to the registered two-width box is numerically zero. This box deliberately allows the extrema of different bins to come from different calibrations. It supplies an exclusion check and cannot determine a joint experimental probability for the coherent theory.

The nominal linear propagation using the within-source statistical and systematic correlations but zero cross-source covariance gives χ² 1.99. The conservative linear covariance bound allowing arbitrary inter-source dependence gives 0.66. These diagnostics depend on the local linear approximation. The central-value failure, finite threshold uncertainties, nonlinear phase response, possible common detector effects and unknown cross-source covariance prevent a precise empirical test of transfer at the fixed calibration. The fourth bin still permits permanent dephasing considered in isolation. A rival with freely chosen daughter-bin interference coefficients can match all four readings. [Frozen forecasts](forecast.json) · [Scores](score.json) · [Original preregistration](https://github.com/prabhatg/no-time-physics/commit/b45ff7afecd5b86c4870dc22316775ad3f72bb54)

## What entered the clock reading

The initial D* tag identifies the meson's flavour at production. A two-component neutral-meson evolution and strong final-state amplitude phases connect this tag to a decay-time trend in the selected daughters. The strong interaction enters through measured phases and coherence factors; mixing and flavour-tagged decay amplitudes supply the weak-interaction dynamics. The detector already supplies a reconstructed proper time, D lifetime unit and measurement of final-state kinematics. This is evidence of daughter-state-dependent interference in a clocked experiment. It cannot establish emergence of proper time, a spatial metric, ℏ, c or G. A follow-up with independent mixing and threshold calibrations, released joint likelihoods and a different detector could determine whether the central-value tension persists. The missing daughter-resolved hydrogen-like iodine measurement in LAW-0014 is unchanged.

The earlier LHCb measurement defines x_CP and y_CP in a disjoint reconstructed final state. We use those observables under CP conservation. Its erratum changes the sign of the transformed weak phase, which is not used by this comparison. The threshold source is the arXiv v3 PDF and its threshold-only Tables 21 and 22. The authors' physics conclusions were known when the study was chosen, and partial sign glyphs were visible at source screening. Numeric target extraction followed the public freeze. [Threshold calibration](https://arxiv.org/abs/2103.05988v3) · [Mixing calibration](https://doi.org/10.1103/PhysRevLett.127.111801) · [Erratum](https://doi.org/10.1103/PhysRevLett.131.079901) · [Family claim](https://github.com/prabhatg/no-time-physics/issues/34)
