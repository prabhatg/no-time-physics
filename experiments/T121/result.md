# T121 · Can the same redshift predict a trapped massive-field beat clock?

With two positive sheets the massive-mode beat clock read **0.89870963** of its undisturbed rate in the metric fixture and **0.98991291** with photon-specific slowing. The independently constructed elastic clock in T120 gave 0.88877964 and 0.94311717 under the same conditions. A finite apparatus can respond differently to the same field even when both material clocks couple to the same local metric. The first two eigenfunctions, dispersion and boundary conditions matter to the measured frequency difference.

An independent continuum shooting solution reproduces the metric/medium distinction. Across all four source profiles and the zero-source controls, its largest eight-cycle fringe discrepancy with the finest finite-volume result was 0.00000896; with the 32-mode predictor it was 0.00001416. Shifting the interior calibration by half a count moved any held shooting fringe by at most 0.000000695. These bounds are numerical and instrument-resolution checks. [Shooting method](shooting/README.md) · [Continuum values](shooting/check.csv)

The benchmark assumes the massive Klein–Gordon equation, ideal two-mode preparation, a stationarily timed boundary analyzer and fixed mass scale. A classical massive wave supports the same beats. A quantum interpretation sets c=ħ=1 and does not measure Planck's constant. [Curved-spacetime operator](https://doi.org/10.1007/s00023-025-01647-y)

## How the predictions were tested

A reference transition registered 100,000,000 cycles while the short-fixture interior transition registered 95,839,047. The fitted coupling was 0.084999990653. The experiment committed this fit and both rivals’ numerical forecasts before generating the held readings. The predictor was given the source positions, strengths, boundary geometry and candidate field laws. The source coupling was the only fitted parameter. Each pass count below excludes the flat control and retains all eligible predeclared source/energy combinations.

| Synthetic fixture | Frozen forecast | Held rows passing | Largest absolute error |
|---|---|---:|---:|
| metric | metric | 4/4 | 1.64695973e-05 |
| metric | photon medium | 0/4 | 1.9169832 |
| metric | lapse only | 0/4 | 1.9169832 |
| photon medium | metric | 0/4 | 1.91697874 |
| photon medium | photon medium | 4/4 | 1.00161783e-05 |
| photon medium | lapse only | 4/4 | 1.00161783e-05 |

Errors use complex phase distance after eight flat periods, with limit 0.01. The flat controls gave unit ratio in both worlds. The largest 512-to-1024-grid change was 2.590783e-05 in score units at the stored precision, below the 0.0005 registered refinement limit. The table represents deterministic synthetic instrument readings. There are no sampled population error bars. The simulations use an explicit boundary time; a common static source alone does not yield an emergent-time dynamics.

[Protocol](protocol.md) · [Frozen numerical forecasts](predictions.csv) · [All measured ratios and errors](observations.csv) · [Instrument records](raw.csv) · [Figure](figure.svg) · [Replay](README.md)
