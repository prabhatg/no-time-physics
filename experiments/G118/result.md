# G118 · Can one mode filter tell early from late?

At unit bandwidth the nominal filter accepted 0.367879 for either a +1 or −1 delay, down from 1 at zero delay. Timing magnitude transfers under this calibration, but the sign is unobservable with this filter alone.

## What was tested

Send a unit Gaussian spectral packet of rms angular bandwidth s through a delay d. Count the fraction in the original mode. For a transform-limited Gaussian, capture = exp(−s²d²). Test delay reversal and two bandwidths. An energy-only counter predicts unit capture at every delay.

The separate forecast and simulated instrument agreed on 8 of 8 frozen cases within 1e-10 probability. The maximum absolute error was 6.66e-16. The largest rival discrepancy was 0.981684 on case 8, where the instrument read 0.0183156 and the competing rule gave 1. These are deterministic model comparisons. One receiver cannot determine the sign. The delay, frequency axis and filter are supplied.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
