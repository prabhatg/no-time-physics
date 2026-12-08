# G151 · Two echo speeds separate a common dwell from a length

Lengths 3 and 4 had exactly matched fast-probe delay distributions after the second fixture's dwell center shifted from 20 to 18 ticks. The second speed recovered the signed length difference +1. When only the slow probe acquired two extra ticks at true length 3, the same estimator reported length 4.

Both instruments observe phase quadratures on repeat preparations. With phase rate ω, speed u and a common delay law K, the complex port reading per launch is p E[exp(iωK)]exp(iω2L/u). The quotient of slow and fast readings removes the common gate and the full common dwell factor wherever the latter is nonzero. At calibrated speeds 1 and 1/2, the principal phase divided by 0.4 is the reported length. All twelve in-range fixtures recovered lengths to within 10⁻¹⁰, including two distributed dwell laws and a fixed dwell. An out-of-range length of 9 returned −6.707963, which differs by the full phase period in length units.

The reader requires two known speeds, stable readout phase, equal dwell response, nonzero contrast and a known unwrapping range. In particular, an uncalibrated differential wait exactly imitates distance in this apparatus. Time readouts alone cannot fix those conditions. This is an independent ranging inference in a prescribed stationary one-dimensional geometry.

An exact post-scoring algebra check discharged four negated claims using Z3, including unwrapped uniqueness and the signed differential-wait bias. Lean 4.19.0 independently kernel-checked uniqueness on an integer calibration grid. The algebra does not establish that a physical device shares the same delay for both probes. [Formal supplement](formal/README.md)

[Frozen protocol](protocol.md) · [Numerical readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
