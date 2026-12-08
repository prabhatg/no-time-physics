# T55 · Reabsorption with a mismatched returning packet

Use the same T54 A cell at two contacts. Delay the returning envelope and set the baseband phase reference to f radians. Read excited population after the second contact.

With calibrated emission p, survival = |1−p−p exp(if) exp(−d²/2)|². The orthogonal packet bypasses the second coupling. A perfectly matched single-mode clock treats every return as d=0.

## Prespecified score

Compare every ordered row in inputs.json against the separate instrument output with absolute tolerance 1e-10 probability. At least one held-out case must miss the competing reading by more than 0.25 in these units. Retain both successes and failures in checks.csv. Inputs enumerate all preparations deterministically. No sampling seed or experimental noise is assumed. The raw simulated reading is the measured column of observations.csv.

## Inputs and interpretation

In the optical model angular frequency and delay are reciprocal instrument units. A packet contains one excitation per occupied input. The Born rule, complex mode amplitudes and ideal readout are supplied. No mechanical support or active gravitational source is simulated. Reuses the T54 calibrated p=0.36, not a complete mechanical return. The router, delay, phase and unit bandwidth are supplied.

[Two-photon interference review](https://doi.org/10.1140/epjd/s10053-022-00525-0)
