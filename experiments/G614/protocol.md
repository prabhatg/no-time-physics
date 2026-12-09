# G614 · Energy and angular acceptance separate a Fierz-like slope from a constant

**Question.** Conditional mean u under density proportional to (1+a p/(E+b m) u)(1+s u). Compare the same weak model across independently calibrated energy slices.

**Model.** Set p=√(E²−m²), k=Q−E and u=cos(e,ν). The recoil momentum magnitude is |q|=√(p²+k²+2pku). Conditional u-density is (1+a p/(E+b m) u)/2. Compute angular expectations by 96-point Gauss quadrature on each smooth, threshold-split segment. The independent sampler inverts this angular CDF and adds the longitudinal and transverse momentum components before operating the detector.

**Rival.** Set b=0 and retune a to match the exact angular slope at reference Eref=.75. Keep the same measured odd acceptance s in both models.

**Calibration and controls.** Set E using electron reference lines; calibrate s with isotropic particles; choose enhanced b for a detector stress test and include a physical-sized a case.

**Registered configurations.** matched energy, hard energy, soft energy, reversed acceptance, physical slope stress. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** selected mean angular cosine.

**Reader and evaluator.** A fixed-energy slice of allowed neutron beta decay uses supplied Q, electron mass, one V−A coefficient, known rest preparation, and ideal spherical coverage. The neutrino is inferred by momentum conservation. The model supplies Euclidean drift length L, detector acceptance and the nonrelativistic recoil velocity scale p_unit/M; the calibrated flight-time unit is external.

**Reason for this comparison.** G610 missed the revised aSPECT coefficient by 3.41 propagated standard errors (joint two-instrument chi-square 11.96 for two degrees). The finite-width T549 flight produced a Ramsey sign opposite the mean-delay rival. Test whether retarding work, recovery, accidental partners, nonlinear gain or an energy-dependent angular law can each bias a detector. These interventions are hypothetical, and are not fits to either real instrument.


