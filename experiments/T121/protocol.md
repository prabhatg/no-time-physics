# T121 · Can the same redshift predict a trapped massive-field beat clock?

## Frozen question and eligibility

Excite the first two clamped modes of a massive scalar matter-wave analogue. A boundary gradient pickup resolves their frequency difference. Predict its complex beat phase after eight zero-source beat cycles from the same atomic calibration. Dispersion and spatial variation of the mass term give this clock a different weighting of the corridor from the elastic clock.

All four nonflat held source profiles, both designated worlds and every listed channel are retained. No selected launches, filtering or re-fitting are used. The primary physical forecast is the metric rule in the metric fixture. The same metric rule is scored unchanged in the photon-medium fixture as a transfer stress test. The photon-medium rule and the lapse-only rule remain registered comparisons; they give the same massive-material forecasts. Preserve positive and negative source signs. The zero-source row is a mandatory normalization check. The preregistered ratio is measured observable divided by the same instrument’s flat observable.

## One calibration

In a separate corridor of coordinate length L=0.5 the reference clock counts 100,000,000 cycles while an identical point transition held above a unit sheet at x=0.25 counts full cycles (nearest integer). The support and ideal lossless stationary frequency link to the boundary are supplied. A time-independent link delay cancels in a successive-cycle ratio. The calibrated relation is interior/reference = exp(−k f) with f=0.5 at the calibration site. Take k=−log(ratio)/0.5 without fitting any held readings. The count rounding contributes at most 0.5/100,000,000 in ratio. The short atomic count is generated once from the calibration fixture by calibrate.py. All five B38 experiments carry the same count and k. Material parameters such as the flat mode, rest mass, or pitch are independently specified device properties.

The forecast is a conditional forward prediction for known held source strengths and support positions. It is not a route-blind inference on the B35 carrier. Its isolated working directory contains the measured calibration, inputs.json, experiment identifier, common.py and forecast.py. The device coupling and the held evaluator are inaccessible there. Commit predictions.csv before running apparatus.py. The four held profiles are an inner sheet, a positive pair, its signed reversal, and a dipole. Signed sources represent changes around an unspecified supported background. Public fixture data are in inputs.json.

## Field, physical units and rival mechanisms

Held boundary coordinates are x=0 and x=1, with Dirichlet f=0 on each wall. The static 1+1 geometry has signature (−,+), ds²=−N² dt²+B² dx². The shared local gravitational potential shape obeys −f''=4Σaᵢδ(x−sᵢ); its Dirichlet Green function is 4 min(x,s)(1−max(x,s)) for a unit sheet on a unit interval. The evaluator solves the tridiagonal discrete Poisson equation. The forecaster uses the Green solution. A fixed external source, stable supports, a spatial coordinate unit, stationary slicing, boundary time, c=1, and the exponential lapse N=exp(−kf) are supplied. The common source response k is inferred within this specified profile, not independently identified as Newton's G. Matter changes the generator geometry by this supplied scalar prescription. No stress-energy conservation equation, dynamical metric, backreaction, propagating tensor degrees of freedom or Einstein field equation is evolved.

| Rule | Spatial factor B | Photon index | Lapse |
|---|---|---|---|
| Metric | exp(+kf) | 1 | exp(−kf) |
| Photon medium | 1 | exp(+kf) | exp(−kf) |
| Lapse only | 1 | 1 | exp(−kf) |

Both metric and photon-medium rules are used as generative fixtures; predictions are scored in both. The spatial and photon coefficients were chosen equal in these rivals. The short redshift observation gives no independent measurement of them. The alternatives illustrate why successful transfer under one rule does not derive its universal coupling. The elapsed boundary-time variable is an explicit generator input. Local readouts and event counts compare instruments inside that model.

## Observable, numerical control and failure rule

Supply the massive Klein–Gordon equation with μ=7 in inverse boundary length units. The generalized Sturm–Liouville coefficients are N/B on the gradient, μ²NB on the field, and B/N on inertia. The forecaster projects onto 32 sine functions with 64-point Gauss integration per smooth interval. The evaluator uses a finite-volume tridiagonal eigenproblem on three grids; the raw record gives ω₁ and ω₂ in radians per boundary time unit. Assume ideal preparation and readout. A conventional quantum interpretation assumes ħ and fixes μ=mc/ħ. A classical dispersive field gives the identical simulated beat.

The clock readout is exp[i 2π·8·(ratio−1)]. Both quadratures are measured by an ideal phase reference after eight flat-clock cycles. Fail if the complex-plane distance from the frozen forecast exceeds 0.01 in any held row. Phase is in radians and ratios retain the unwrapped frequency information. The phase comparison uses a stationary reference duration, not a traveling-clock reunion. For every row report the absolute score and a pass/fail flag. Compare the finest (1024-cell) and preceding (512-cell) source-grid readouts in the same decision units, with tolerance 0.0005. The 256-cell raw records are also retained. The simulations are deterministic, so refinement differences and device quantization are distinct from counting statistics. No random sample or confidence interval is implied. Changes relative to the flat fixture and the opposite-signed source serve as independent polarity and null checks. A mode shift, travel time or length is only an observation of this idealized instrument in a synthetic source.

The held rows are first generated only after the predictor, scoring and frozen numerical predictions have been committed. Read raw.csv for individual spectral, crossing or placement records, instrument.csv for the raw-to-normalized reduction, and observations.csv for forecasts, residuals and decisions. The figure plots signed ratio changes; phase scores use the full complex phasor in both quadratures.
