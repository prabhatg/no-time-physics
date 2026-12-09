# T191 · Two stationary clock readings in a known exterior

Predict the signed inner/outer proper-rate ratio minus unity at fixed areal radii. A spatial-only change serves as a degeneracy control.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| exterior | 64 / 64 | 9.373058e-14 |
| flat_space | 64 / 64 | 9.373058e-14 |
| omit_heat | 51 / 64 | 0.02891597 |

## A case to inspect

For setting **0.8-0.6-0.4-5.0-16.0-retained** the rate reading was **-0.11545629**. The exterior rule gave -0.11545629. The flat space rule gave -0.11545629. The omit heat rule gave -0.086540312. The matched-lapse flat-spatial metric passes every clock case. Spatial curvature needs a separate measurement.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
