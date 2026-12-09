# G612 · The recoil-energy mean conditional on a mechanical threshold

**Question.** Mean squared recoil momentum among events exceeding an energy threshold. Retain the complete electron-trigger denominator and conditional coincidence denominator.

**Model.** Set p=√(E²−m²), k=Q−E and u=cos(e,ν). The recoil momentum magnitude is |q|=√(p²+k²+2pku). Conditional u-density is (1+a p/(E+b m) u)/2. Compute angular expectations by 96-point Gauss quadrature on each smooth, threshold-split segment. The independent sampler inverts this angular CDF and adds the longitudinal and transverse momentum components before operating the detector.

**Rival.** Assume isotropic relative momenta in the selected recoil cohort.

**Calibration and controls.** Calibrate the threshold with independent momenta and masses. Zero input correlation supplies a matched null. The enhanced angular slope is an instrument stress control around the physical-sized input.

**Registered configurations.** isotropic calibration, weak coupling, low threshold, strong tag slope, high threshold. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** conditional momentum squared.

**Reader and evaluator.** A fixed-energy slice of allowed neutron beta decay uses supplied Q, electron mass, one V−A coefficient, known rest preparation, and ideal spherical coverage. The neutrino is inferred by momentum conservation. The model supplies Euclidean drift length L, detector acceptance and the nonrelativistic recoil velocity scale p_unit/M; the calibrated flight-time unit is external.

**Reason for this comparison.** The reversed-spin T547 gate changed the selected mean age to 1.027158 lifetimes against the age-only 0.905472. G608 retained −0.06405 energy–direction covariance. Change apparatus to neutron electron/proton coincidences; test explicit flight, angle and spin retention on simulated trajectories and published fits.


