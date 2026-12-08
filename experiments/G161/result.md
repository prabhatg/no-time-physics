# G161 · A common counter induces different wait distributions after a deadline

At true length 2 and deadline 12, the two-speed phase estimator reported 0.961022. The two probes used identical local counters. The faster echo left more of the fixed deadline for the counter to finish. Fast and slow acceptances were 0.061066 and 0.020747 per original launch. Inverting those two fractions with the calibrated counter distribution recovered 2.000000.

G151's cancellation assumes a common distribution of waits among the echoes that reach the analyzer. Here the fixed total deadline D restricts a flight of duration r=2L/u to waits τ≤D−r. Even if both detectors have the same unconditional first-passage law, their selected means and complex phase kernels can differ. We computed the complex signal by integrating the clock's first-passage flux and compared a matrix solution with independent quadrature.

The acceptance reader uses the known gate probability and strictly increasing first-passage CDF F. Its two inverse-CDF readings are the remaining local time budgets D−2L/u. Their difference divided by the known difference in round-trip slowness recovers L. All in-domain cases recovered the fixture length to within 10⁻⁸. At L=3 and D=12 the slower flight consumes the full deadline. Its return phase is undefined and was retained as a missing reading.

This result narrows the earlier ranging claim to matched **selected** delay laws, and quantifies when an observed counting efficiency can supply the missing information. It assumes a calibrated CDF, known gate efficiency and speeds, an external deadline, an established length unit and effectively exact ensemble fractions. Finite samples near zero or saturated acceptance will amplify inference error. This experiment does not derive a metric from the generated event order.

[Frozen protocol](protocol.md) · [Case readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)

### Collective transport in a separate apparatus

A ring with reversible local exclusion updates and a conserved particle count exhibited a relaxation exponent of 1.9915 ± 0.0097 (Monte Carlo standard error). A local counter calibrated at half filling read 0.125 of the same proposal exposure in the one-particle preparation. This independent experiment tests whether counting local interactions transfers across changes in density. [Transport comparison and data](transport/result.md)
