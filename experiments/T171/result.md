# T171 · Two-clock precision for the material action ratio

All four fine-resolution realizations separated 1 from 1.12 using the nominal pointwise 95% interval. At coarse resolution the shared light fixture admitted both ratios. Correlated readings from two clocks are therefore informative only at a stated precision.

| Fixture | World | Readout | Inferred ratio | Closed 95% interval | Width |
|---|---|---|---|---|---|
| light | shared | fine | 1.006331 | [0.9965634, 1.0161324] | 0.019569 |
| light | shared | coarse | 1.044410 | [0.9334652, 1.1553892] | 0.221924 |
| light | material_shift | fine | 1.118468 | [1.1084992, 1.1284741] | 0.019975 |
| light | material_shift | coarse | 1.163764 | [1.0528019, 1.2747660] | 0.221964 |
| heavy | shared | fine | 1.003547 | [0.9939878, 1.0131399] | 0.019152 |
| heavy | shared | coarse | 0.995437 | [0.8873109, 1.1035970] | 0.216286 |
| heavy | material_shift | fine | 1.121710 | [1.1119345, 1.1315232] | 0.019589 |
| heavy | material_shift | coarse | 1.108146 | [1.0000034, 1.2163265] | 0.216323 |

## Frozen numerical comparisons

| Device world | Forecast | Within criterion | Largest error / threshold | Reading |
|---|---|---|---|---|
| material_shift | material_shift | 4 / 4 | 0.11665 | joint_phase_pair |
| material_shift | shared | 1 / 4 | 103.80704 | joint_phase_pair |
| shared | material_shift | 2 / 4 | 90.80445 | joint_phase_pair |
| shared | shared | 4 / 4 | 0.91723 | joint_phase_pair |

Both absolute clock readouts include their distinct freely running rest terms. Their geometric phases scale as the square of the calibrated drive gain. Instrument correlation is 0.72. The full two-dimensional consistency statistic passed all four realizations for each matching material. The ratio interval and joint statistic test different features of the two readings. In the heavy shifted coarse case, the lower endpoint exceeds 1 by only about 0.0000034. That exclusion is particularly sensitive to calibration, noise and rounding; the raw values and full-precision interval are retained. These are individual intervals for simulated readings with a known noise law.

The reference slope was 0.9456583 ± 0.0019799 radians per 10⁻³⁴ J s of independently metered action. The reference phase and common mechanical action-scale contributions to its standard uncertainty were 0.0013813 and 0.0014185. The assumed work-to-internal-energy conversion and the shared duration and force standards limit what this synthetic transfer says about a universal action scale. The pulse scheduling and quantum evolution were supplied. [Meter records](reference.csv) · [Calibration and uncertainty](calibration.json).

[Physical assumptions and registered tests](protocol.md) · [Raw instrument readings](raw.csv) · [Numerical forecasts](predictions.csv) · [All scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The protocol/code freeze was `15b332cccea4a69afbc19ddb087ca376a5f6cf88` and the numerical forecast commit was `b162cbaad302f77b234f806b61706bc2bd99c5f4`.
