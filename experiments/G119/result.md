# G119 · Two-photon timing with a frequency mismatch

A frequency offset of two bandwidth units at zero delay gave 0.316060 opposite-port coincidences per pair. A unit delay at zero detuning gave the same result. A zero-delay frequency calibration matters for ranging with this single reading.

## What was tested

Send one independent Gaussian photon into each input of a balanced splitter. Delay one packet by d and shift its central angular frequency by b, at unit bandwidth. Count opposite-port detections per input pair. Coincidence = (1−exp(−d²−b²/4))/2. Compare matched photons, delay and detuning. A calibrated delay-only model ignores b, and can confuse a frequency offset with travel.

The separate forecast and simulated instrument agreed on 9 of 9 frozen cases within 1e-10 probability. The maximum absolute error was 1.34e-14. The largest rival discrepancy was 0.31606 on case 3, where the instrument read 0.31606 and the competing rule gave 0. These are deterministic model comparisons. The two single-photon inputs, balanced splitter and spectral units are assumed. This is an exchange-interference benchmark.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
