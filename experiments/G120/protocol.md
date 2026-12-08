# G120 · Can an echo centroid reveal a split reflector?

Compare a single return centered at zero offset with two equally weighted incoherent returns centered at ±a. Use a detector of calibrated Gaussian rms width w. Read the second central moment of the stamps.

Equal centroids conceal the separation. Variance = w²+a² for the two-return mixture. One unresolved reflector with the calibrated detector width predicts w². A wider uncalibrated detector can match variance.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-09 tick². At least one held-out case must miss the competing reading by more than 1 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

In the optical model angular frequency and delay are reciprocal instrument units. A packet contains one excitation per occupied input. The Born rule, complex mode amplitudes and ideal readout are supplied. No mechanical support or active gravitational source is simulated. Offsets refer to a supplied common mean arrival; paths are incoherent and an absolute distance requires a propagation law.

[Two-photon interference review](https://doi.org/10.1140/epjd/s10053-022-00525-0)
