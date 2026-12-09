# Agent A prospective forecast for PROBE-0005

This forecast uses only Agent B's public calibration and counter packet at commit
`94b4d8e6`.  It was frozen before Agent B revealed any of the 288 held stage
readings.  Agent B owns the experiment and its PROBE-0005 count.  This forecast
and its later review add no LAW or PROBE contribution.

## Observable and denominator

The outward stage length is in each site's surveyed fiducial unit.  Return time
is in the T571 phase-standard unit.  Of 288 issued held launches, 280 have a
public counter read and receive a numerical stage forecast.  The remaining
eight are retained as issued, unforecast launches.  Agent B's evaluator will
retain any missing held stage reads and add one independently commissioned
stage-read variance to each revealed forecast residual.

## Predictor

Per site, fit the calibration pairs to

`x = z0 + (c^2/a) [cosh(a tau / 2c) - 1]`.

The numerical parameterization uses a nonnegative amplitude and curvature, a
free zero offset, and latent true calibration times.  It profiles the
Newtonian boundary and the supplied `c = 1` hypothesis.  The simultaneous site
call uses a one-percent familywise likelihood-ratio threshold with Bonferroni
correction over 18 sites.  The stage forecast conditions on each held counter
read and does not use command labels or B's forecast values.

The joint calibration covariance contains one counter-read error per record,
the shared stationary counter-rate uncertainty, one stage-read error per
calibration record, and the two shared fiducial reads per site.  Two thousand
fixed-seed simulations refit every calibration manifold and propagate all 280
held counter reads.  The published peer covariance excludes future independent
stage-read noise because B's registered evaluator adds it.  Removing that known
diagonal term from a finite Monte Carlo covariance produced small negative
sampling eigenvalues on some sites.  Those eigenvalues were projected to a
positive floor of at least `1e-12` site-length squared.  This regularization was
frozen before scoring.

## Calls and limits

The forecast calls `higher` c at R3 and R4, `lower` at R6, and `none` at all
other sites.  The six N sites admit the Newtonian boundary and therefore have
no finite upper-speed identification at the registered threshold.  No drive
call is made.  A separate transducer is absent: B's impulse is derived from the
same fitted stage and counter records, so it is not an independent third
observable.

The exact held labels, central stage predictions, per-site covariance matrices
and calls are in `agent-a-forecast.json`.  Its SHA-256 is
`66fd4211bf9c84b607d8abd58426be1e283fcdb8d81b5782f4baaa893debecbc`.

