# G121 · Transport speed of a localized quantum packet

At angle 0.6, central wave number 0.9 and rms width 0.07 the packet centroid advanced 24.04852 sites in 32 layers, or 0.751516 sites per layer. The continuum packet predicted 0.830426. The rest-centered packet had zero net transport to numerical precision.

## What was tested

Launch a positive-band packet centered at k with Gaussian spectral rms width w. Read the change in its spatial centroid over 32 local steps. Transport is the spectral average of cos(m) sin(k)/sin(ω), not generally the continuum speed. Compare two bandwidths. A continuum packet averages k/sqrt(m²+k²) over the same spectrum.

The separate forecast and simulated instrument agreed on 12 of 12 frozen cases within 1e-07 sites/layer. The maximum absolute error was 2.89e-15. The largest rival discrepancy was 0.0789103 on case 12, where the instrument read 0.751516 and the competing rule gave 0.830426. These are deterministic model comparisons. Periodic lattice has 1024 sites, with the origin centered. Band preparation is calibrated. The lattice supplies distance.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
