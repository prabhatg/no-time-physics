# G608 · Coincidence of an energy tag and a terminal spin record

**Question.** Covariance between the binary energy-band flag and the signed hemisphere on every decay inside the time gate, including energies outside the band.

**Model.** In normalized time the differential probability per issued stop is exp(−t) x²[(3−2x)+P u (2x−1)cos(phase(t))] dt dx du, for positron energy fraction x and direction cosine u. The phase is phi+w*t until a specified ideal echo reversal. Compute closed integrals over the energy and time windows. Independent seeded event generation samples the energy by rejection and then inverts the angular CDF.

**Rival.** Use the correct individual marginals and independently pair energy and angle, forcing covariance zero.

**Calibration and controls.** An unpolarized source or an all-inclusive energy bin gives zero covariance. Use energy and direction readers on the same decay.

**Registered configurations.** unpolarized, static endpoint tag, reversed spin, rotating source, all energies. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** covariance of binary and signed tags.

**Reader and evaluator.** Positive muons start at rest, polarized along the analyzer, with an externally calibrated exponential mean life. A uniform field sets angular speed in radians per mean life. The massless leading V−A spectrum, stable timing electronics, perfect angular sign, and independent energy endpoint are supplied. The clock and weak interaction law are model inputs.

**Reason for this comparison.** T520 resolved a positive covariance between phase and recoil records. Test which correlations survive when the terminal local event is a three-body weak decay, beginning with a real random terminal time and a polarization-sensitive lepton tag.


