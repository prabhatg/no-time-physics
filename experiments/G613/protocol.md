# G613 · Two-point mechanical calibration tests a nonlinear recoil reader

**Question.** Mean marked squared recoil momentum from a sensor with transfer y=q²+curve*q²*(q²−anchor).

**Model.** Set p=√(E²−m²), k=Q−E and u=cos(e,ν). The recoil momentum magnitude is |q|=√(p²+k²+2pku). Conditional u-density is (1+a p/(E+b m) u)/2. Compute angular expectations by 96-point Gauss quadrature on each smooth, threshold-split segment. The independent sampler inverts this angular CDF and adds the longitudinal and transverse momentum components before operating the detector.

**Rival.** Use unity gain on zero and the anchor, then extrapolate linearly.

**Calibration and controls.** A third independent monoenergetic injection fixes curvature before the weak events. The rival uses only the zero and anchor reference. Use both signs of curvature and an exactly linear control.

**Registered configurations.** linear sensor, upward curvature, downward curvature, hard electron, soft electron. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** mean marked momentum squared.

**Reader and evaluator.** A fixed-energy slice of allowed neutron beta decay uses supplied Q, electron mass, one V−A coefficient, known rest preparation, and ideal spherical coverage. The neutrino is inferred by momentum conservation. The model supplies Euclidean drift length L, detector acceptance and the nonrelativistic recoil velocity scale p_unit/M; the calibrated flight-time unit is external.

**Reason for this comparison.** G610 missed the revised aSPECT coefficient by 3.41 propagated standard errors (joint two-instrument chi-square 11.96 for two degrees). The finite-width T549 flight produced a Ramsey sign opposite the mean-delay rival. Test whether retarding work, recovery, accidental partners, nonlinear gain or an energy-dependent angular law can each bias a detector. These interventions are hypothetical, and are not fits to either real instrument.


