# T548 · A retimed proton gate after neutron beta decay

**Question.** Fraction of electron-triggered issues with a recoil arriving before gate. A fixed spherical drift maps v=|q| into t=L/v.

**Model.** Set p=√(E²−m²), k=Q−E and u=cos(e,ν). The recoil momentum magnitude is |q|=√(p²+k²+2pku). Conditional u-density is (1+a p/(E+b m) u)/2. Compute angular expectations by 96-point Gauss quadrature on each smooth, threshold-split segment. The independent sampler inverts this angular CDF and adds the longitudinal and transverse momentum components before operating the detector.

**Rival.** Replace the recoil kinetic energy with its conditional mean before converting to a deterministic arrival time.

**Calibration and controls.** Use monoenergetic velocity references for drift L and clock; an open timing window accepts every recoil.

**Registered configurations.** wide reference, near crossover, short gate, hard electron, slow gate. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** early proton fraction.

**Reader and evaluator.** A fixed-energy slice of allowed neutron beta decay uses supplied Q, electron mass, one V−A coefficient, known rest preparation, and ideal spherical coverage. The neutrino is inferred by momentum conservation. The model supplies Euclidean drift length L, detector acceptance and the nonrelativistic recoil velocity scale p_unit/M; the calibrated flight-time unit is external.

**Reason for this comparison.** The reversed-spin T547 gate changed the selected mean age to 1.027158 lifetimes against the age-only 0.905472. G608 retained −0.06405 energy–direction covariance. Change apparatus to neutron electron/proton coincidences; test explicit flight, angle and spin retention on simulated trajectories and published fits.


