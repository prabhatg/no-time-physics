# T550 · A decelerated proton can miss the phase reader

**Question.** Per issued sine at the terminal proton mark under a prescribed radial force with work V; a recoil turning before the shell contributes zero.

**Model.** Set p=√(E²−m²), k=Q−E and u=cos(e,ν). The recoil momentum magnitude is |q|=√(p²+k²+2pku). Conditional u-density is (1+a p/(E+b m) u)/2. Compute angular expectations by 96-point Gauss quadrature on each smooth, threshold-split segment. The independent sampler inverts this angular CDF and adds the longitudinal and transverse momentum components before operating the detector.

**Rival.** Use a free-shell clock calibrated with the field off and treat all recoils as returns.

**Calibration and controls.** The signed potential work is calibrated separately; a free drift and a zero-frequency phase probe supply controls.

**Registered configurations.** unpowered field, retarding work, accelerating work, more retardation, silent phase. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** signed phase per issue.

**Reader and evaluator.** A fixed-energy slice of allowed neutron beta decay uses supplied Q, electron mass, one V−A coefficient, known rest preparation, and ideal spherical coverage. The neutrino is inferred by momentum conservation. The model supplies Euclidean drift length L, detector acceptance and the nonrelativistic recoil velocity scale p_unit/M; the calibrated flight-time unit is external.

**Reason for this comparison.** G610 missed the revised aSPECT coefficient by 3.41 propagated standard errors (joint two-instrument chi-square 11.96 for two degrees). The finite-width T549 flight produced a Ramsey sign opposite the mean-delay rival. Test whether retarding work, recovery, accidental partners, nonlinear gain or an energy-dependent angular law can each bias a detector. These interventions are hypothetical, and are not fits to either real instrument.


