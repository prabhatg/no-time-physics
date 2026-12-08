# G123 · First return sensitive to the end of a chain

For 6 versus 7 sites and alternating hoppings 0.5 and 1, the first boundary-sensitive return moment was order 12. Its increment was 1/64. In the uniform chain the increment was 1 at the same order. Link count fixed the earliest moment, while hopping fixed its weight.

## What was tested

Compare boundary moments <0|H^n|0> on L and L+1 sites with alternating positive hopping a,b. Observe the first missing closed return at the head. Moments agree below 2L. At 2L only the straight out-and-back walk across the missing bond contributes. Measure longer minus shorter. A counter sensitive only to path length assigns unit amplitude to that newly allowed path.

The separate forecast and simulated instrument agreed on 18 of 18 frozen cases within 1e-09 moment in reference hopping units. The maximum absolute error was 7.39e-13. The largest rival discrepancy was 0.984375 on case 15, where the instrument read 0.015625 and the competing rule gave 1. These are deterministic model comparisons. These are Hamiltonian moments, obtainable from spectral weights, not physical arrival ticks. Link count and the hopping Hamiltonian are supplied.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
