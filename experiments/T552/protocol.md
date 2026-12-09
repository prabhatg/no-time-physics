# T552 · First-hit competition in a delayed recoil tag

**Question.** Fraction of all electron triggers whose first registered partner is an accidental. With probability eff a real proton arrives at delay; otherwise wait to gate. A monitored sideband supplies a Poisson accidental rate r.

**Model.** At each electron start draw a true-return flag and an independent exponentially distributed waiting time to the first background hit. Compare the background time with the true delay if a true event exists and the window length otherwise.

**Rival.** Allow accidentals only on issues without a true proton.

**Calibration and controls.** Calibrate r on sideband gates with the real source off, and efficiency and delay on tagged charge pulses. Rate-zero and efficiency-zero are matched controls.

**Registered configurations.** zero accidental rate, competing hits, short true delay, high occupancy, no real protons. Exact held-out interventions, parameters and reference configurations are recorded in inputs.json. Numeric candidate and rival are in forecasts.json. No fitting to held-out residuals.

**Scoring.** A configuration fails if |forecast − measured| exceeds 0.010 in the observable units. With 240,000 independent simulated issues per gate, retain the measured Monte Carlo standard error. The fixed absolute tolerance permits near-degenerate models to survive. Each case has its own PCG64 sequence, using seed+i from inputs.json.

**Observable unit.** fraction accidentally paired.

**Reader and evaluator.** Prescribed temporal gate and pulse delay, Bernoulli true-trigger efficiency and a stationary Poisson background independent of the real return. A simulated truth tag identifies the first arrival. Neither a weak matrix element nor a clock rate is inferred.

**Reason for this comparison.** G610 missed the revised aSPECT coefficient by 3.41 propagated standard errors (joint two-instrument chi-square 11.96 for two degrees). The finite-width T549 flight produced a Ramsey sign opposite the mean-delay rival. Test whether retarding work, recovery, accidental partners, nonlinear gain or an energy-dependent angular law can each bias a detector. These interventions are hypothetical, and are not fits to either real instrument.


