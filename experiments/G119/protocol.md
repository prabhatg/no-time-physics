# G119 · Two-photon timing with a frequency mismatch

Send one independent Gaussian photon into each input of a balanced splitter. Delay one packet by d and shift its central angular frequency by b, at unit bandwidth. Count opposite-port detections per input pair.

Coincidence = (1−exp(−d²−b²/4))/2. Compare matched photons, delay and detuning. A calibrated delay-only model ignores b, and can confuse a frequency offset with travel.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 probability. At least one held-out case must miss the competing reading by more than 0.25 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

In the optical model angular frequency and delay are reciprocal instrument units. A packet contains one excitation per occupied input. The Born rule, complex mode amplitudes and ideal readout are supplied. No mechanical support or active gravitational source is simulated. The two single-photon inputs, balanced splitter and spectral units are assumed. This is an exchange-interference benchmark.

[Two-photon interference review](https://doi.org/10.1140/epjd/s10053-022-00525-0)
