# G120 · Can an echo centroid reveal a split reflector?

At unit detector width a centered return had stamp variance 1. Equal returns at offsets ±2 kept the mean zero and raised variance to 5. A single broadened Gaussian of variance 5 would also fit that variance, but gives fourth moment 75 versus 43 in the two-return data.

## What was tested

Compare a single return centered at zero offset with two equally weighted incoherent returns centered at ±a. Use a detector of calibrated Gaussian rms width w. Read the second central moment of the stamps. Equal centroids conceal the separation. Variance = w²+a² for the two-return mixture. One unresolved reflector with the calibrated detector width predicts w². A wider uncalibrated detector can match variance.

The separate forecast and simulated instrument agreed on 8 of 8 frozen cases within 1e-09 tick². The maximum absolute error was 3.46e-14. The largest rival discrepancy was 4 on case 8, where the instrument read 5 and the competing rule gave 1. These are deterministic model comparisons. Offsets refer to a supplied common mean arrival; paths are incoherent and an absolute distance requires a propagation law.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
