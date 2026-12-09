# G610 · One neutron spin calibration predicts two recoil fits

**Question.** Two reported unpolarized neutron electron–antineutrino coefficients. Candidate a=(1−lambda²)/(1+3lambda²); errors in lambda shift both predictions together.

**Model.** This study uses the published fitted value and its stated uncertainty; both model predictions are frozen in forecasts.json, in the same coefficient convention as the cited result. For G610 the revised aSPECT total error supersedes earlier estimates.

**Rival.** Isotropic relative momenta, a=0, with the spin asymmetry calibration unconstrained in that phenomenological rival.

**Calibration and controls.** PERKEO III lambda=−1.27641 ±.00045 statistical ±.00033 systematic in b=0 convention. In the absence of a published cross-experiment detector covariance, treat aCORN and aSPECT apparatus errors as independent; the common calibration contributes (da/dlambda)^2 var(lambda) to EVERY element of the candidate residual covariance.

**Registered configurations.** aCORN combined, aSPECT reanalysis. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** Use a two-sided 1.96 propagated-standard-error marginal bound. For the primary joint score use χ² limits 3.841459 (one degree) or 5.991465 (two degrees), with common calibration retained. No global multiple-comparison claim is made.

**Observable unit.** dimensionless a.

**Reader and evaluator.** Published marginal fitted coefficients and their uncertainties, supplied V−A kinematics, the authors’ instrument and radiation corrections, Gaussian propagated standard errors. This retrospective extraction had public target values visible at design time; no apparatus was operated and no blind prediction is claimed.

**Reason for this comparison.** The reversed-spin T547 gate changed the selected mean age to 1.027158 lifetimes against the age-only 0.905472. G608 retained −0.06405 energy–direction covariance. Change apparatus to neutron electron/proton coincidences; test explicit flight, angle and spin retention on simulated trajectories and published fits.

[PERKEO III calibration](https://pubmed.ncbi.nlm.nih.gov/31322367/). [aCORN combined delayed coincidence](https://arxiv.org/abs/2012.14379). [aSPECT updated integral recoil fit](https://www.ornl.gov/publication/reanalysis-angular-correlation-measurement-aspect-experiment-new-constraints-fierz). The aSPECT 0.00082 is the published total uncertainty, entered once in the sys column as a bookkeeping convention.
