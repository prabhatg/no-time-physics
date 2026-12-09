# G527 · Impulse required for a shell to crest at an outer mark

Choose an outward kick so a shell just reaches a specified outer radius with zero radial velocity. Read the required launching dR/dτ.

7/7 candidate and 1/7 rival readings met the frozen 2e-07 radial proper velocity bound. Of 8 issued, 0 missed the trigger and 1 exhausted their register. At **deeper gate**, rival 0.265274142, observed 0.267597398, signed rival error -0.00232325648. Largest candidate error 3.16414e-15; largest refinement change 0.

A conserved mass jump, including kinetic and negative binding energy, fixes both the moving shell and the orbit-calibrated exterior mass in this radial model.

3+1 Einstein thin-shell junction with −+++ signature, flat interior, vacuum Schwarzschild exterior, G=c=1 and no flux. On the ordinary exterior branch sqrt(1+Rdot²)−sqrt(1−2M/R+Rdot²)=m/R. Hence M/m=e=sqrt(1+v₀²)−m/(2R₀), Rdot²=(e+m/2R)²−1. Radius is inferred from calibrated circumference, the shell proper clock and fixed exterior clock are ideal, and the exterior receiver is held static at 4.5. The candidate quadratures use the energy integral. The clock/mark evaluator separately advances shell acceleration, solves the original junction jump or matches a turning point as appropriate. G and c, Einstein matching, proper time and mark standards are supplied; the experiments give no microscopic clock or material equation of state. [Israel thin-shell junction](https://doi.org/10.1007/BF02710419).

The evaluator records every issued preparation. A reserved finite register whose capacity has already been used is exhausted before acquisition. A source-free preparation that never reaches its trigger remains missed. Values are deterministic dimensionless or geometric-unit calculations, without random draws. Scores are not independent across the different readouts of the same source. The sign is forecast minus observation; the refinement column is fine minus coarse. Baseline and calibrated controls, registered variants and units are in design.json. A model fails a returned case when its absolute error exceeds the preregistered bound; any source-law inference ends at the stated symmetry, metric and material assumptions.

Frozen commit `9d8e4266c72c75d70bff2d543eb1b3d2a0ac6c74`. [Frozen predictions](forecasts.csv) · [Signed readings, including misses](scores.csv) · [Protocol](protocol.md)

![Signed casewise errors; scores.csv has each plotted value.](figure.svg)
