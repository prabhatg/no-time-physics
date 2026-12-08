# T56 · Reading a marked return through a quantum eraser

Mark the two interferometer paths by orthogonal polarizations. Sort analyzer outcomes in the diagonal basis h=±1 or discard the mark h=0. Measure conditional bright probability at phase f and delay d.

Joint path and marker amplitudes predict conditional (1+h cos(f) exp(−d²/2))/2. Each selected mark costs half the launches. Tracing the marker before conditioning predicts one half in every bin.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 probability. At least one held-out case must miss the competing reading by more than 0.25 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

In the optical model angular frequency and delay are reciprocal instrument units. A packet contains one excitation per occupied input. The Born rule, complex mode amplitudes and ideal readout are supplied. No mechanical support or active gravitational source is simulated. Herald probabilities and conditional populations refer to an ideal analyzer. Timing, splitting and rephasing are externally set.

[Two-photon interference review](https://doi.org/10.1140/epjd/s10053-022-00525-0)
