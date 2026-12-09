# T546 · Weak-decay polarimetry after a reversible phase pulse

**Question.** Signed hemisphere yield per issued stop following a reverse-frequency pulse at t_flip; decays before the pulse keep their original phase.

**Model.** In normalized time the differential probability per issued stop is exp(−t) x²[(3−2x)+P u (2x−1)cos(phase(t))] dt dx du, for positron energy fraction x and direction cosine u. The phase is phi+w*t until a specified ideal echo reversal. Compute closed integrals over the energy and time windows. Independent seeded event generation samples the energy by rejection and then inverts the angular CDF.

**Rival.** Propagate the original positive frequency through the reversal.

**Calibration and controls.** Pulse-free gate ends before t_flip; calibrate initial polarization at zero field and the flip sign separately.

**Registered configurations.** before pulse, echo window, early reversal, zero field, reversed preparation. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** signed events per issue.

**Reader and evaluator.** Positive muons start at rest, polarized along the analyzer, with an externally calibrated exponential mean life. A uniform field sets angular speed in radians per mean life. The massless leading V−A spectrum, stable timing electronics, perfect angular sign, and independent energy endpoint are supplied. The clock and weak interaction law are model inputs.

**Reason for this comparison.** T520 resolved a positive covariance between phase and recoil records. Test which correlations survive when the terminal local event is a three-body weak decay, beginning with a real random terminal time and a polarization-sensitive lepton tag.


