# T170 · Metered-action transfer at an internal-state reunion

The short reference spring and phase meter predicted both the phase and the loss of visibility in the shared-response trapped material. Across two unused fixtures, the matching response laws passed all ten scalar and complex comparisons per world. The shared and 12%-shifted materials gave different long-pulse readings despite having the same short reference. Each crossed prediction failed every comparison.

| Fixture | World | Real fringe | Imaginary fringe | Visibility | Phase (rad) |
|---|---|---|---|---|---|
| light | shared | 0.524759 | -0.416140 | 0.669734 | -0.670465 |
| light | material_shift | 0.465333 | -0.434303 | 0.636517 | -0.750921 |
| heavy | shared | 0.682393 | -0.560820 | 0.883278 | -0.687919 |
| heavy | material_shift | 0.622960 | -0.604632 | 0.868135 | -0.770470 |

## Frozen numerical comparisons

| Device world | Forecast | Within criterion | Largest error / threshold | Reading |
|---|---|---|---|---|
| material_shift | impulse | 1 / 10 | 9.74989 | phase |
| material_shift | material_shift | 10 / 10 | 0.02783 | phase |
| material_shift | shared | 0 / 10 | 8.27988 | phase |
| shared | impulse | 1 / 10 | 18.00492 | phase |
| shared | material_shift | 0 / 10 | 8.22720 | phase |
| shared | shared | 10 / 10 | 0.02485 | phase |

A finite-width pulse displaced the two modes differently from an impulse of the same integral. The midpoint-impulse model passed only one of ten readings in each world. In the light shared fixture the motional record reduced visibility to 0.669734. The phase of −0.670465 rad reflects the signed relative action. Evolving independent Fock matrices at two cutoffs checked the result without using the predictor’s displacement formulas. The return denotes recombination of the internal-state measurement; residual motional separation is retained in the trace. The largest matched complex reunion error was 0.000247.

The reference slope was 0.9456583 ± 0.0019799 radians per 10⁻³⁴ J s of independently metered action. The reference phase and common mechanical action-scale contributions to its standard uncertainty were 0.0013813 and 0.0014185. The assumed work-to-internal-energy conversion and the shared duration and force standards limit what this synthetic transfer says about a universal action scale. The pulse scheduling and quantum evolution were supplied. [Meter records](reference.csv) · [Calibration and uncertainty](calibration.json).

[Physical assumptions and registered tests](protocol.md) · [Raw instrument readings](raw.csv) · [Numerical forecasts](predictions.csv) · [All scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The protocol/code freeze was `6a2984880ca71f7e096dd4a3fdf93fe0469e40d8` and the numerical forecast commit was `80159162b5164a4e2568ae8a0d51893cc43fe006`.
