# G609 · A published positron spectrum tests factorized energy and angle

**Question.** The TWIST fitted Michel parameter delta for polarized positive muon decay, conditioned on the published spectrometer correction.

**Model.** This study uses the published fitted value and its stated uncertainty; both model predictions are frozen in forecasts.json, in the same coefficient convention as the cited result. For G610 the revised aSPECT total error supersedes earlier estimates.

**Rival.** At rho=3/4 take delta=1/4 and xi=1. In the massless Michel basis F_AS is then proportional to F_IS, so normalized angular asymmetry is independent of energy. Integrating over the whole energy spectrum cancels the delta term and leaves the same mean asymmetry as delta=3/4.

**Calibration and controls.** V−A predicts delta=3/4. Hold rho fixed at its theoretical value when interpreting the factorized rival; the datum used in the score is the published marginal delta fit only.

**Registered configurations.** TWIST final fit. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** Use a two-sided 1.96 propagated-standard-error marginal bound. For the primary joint score use χ² limits 3.841459 (one degree) or 5.991465 (two degrees), with common calibration retained. No global multiple-comparison claim is made.

**Observable unit.** Michel delta.

**Reader and evaluator.** Published marginal fitted coefficients and their uncertainties, supplied V−A kinematics, the authors’ instrument and radiation corrections, Gaussian propagated standard errors. This retrospective extraction had public target values visible at design time; no apparatus was operated and no blind prediction is claimed.

**Reason for this comparison.** T520 resolved a positive covariance between phase and recoil records. Test which correlations survive when the terminal local event is a three-body weak decay, beginning with a real random terminal time and a polarization-sensitive lepton tag.

TWIST Collaboration, Bayes et al., Phys. Rev. D 85, 092013 (2012), final delta result. [Collaboration paper](https://arxiv.org/abs/1112.3606).
