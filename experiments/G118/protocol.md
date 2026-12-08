# G118 · Can one mode filter tell early from late?

Send a unit Gaussian spectral packet of rms angular bandwidth s through a delay d. Count the fraction in the original mode.

For a transform-limited Gaussian, capture = exp(−s²d²). Test delay reversal and two bandwidths. An energy-only counter predicts unit capture at every delay.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 probability. At least one held-out case must miss the competing reading by more than 0.5 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

In the optical model angular frequency and delay are reciprocal instrument units. A packet contains one excitation per occupied input. The Born rule, complex mode amplitudes and ideal readout are supplied. No mechanical support or active gravitational source is simulated. One receiver cannot determine the sign. The delay, frequency axis and filter are supplied.

[Two-photon interference review](https://doi.org/10.1140/epjd/s10053-022-00525-0)
