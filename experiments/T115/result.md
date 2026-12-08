# T115 · Two material clocks driven by one contact train

Eleven of twelve prespecified complex clock predictions met the 0.01 bound. After five contacts, the two-state clock gave (−0.071406, +0.124483) against a forecast of (−0.078166, +0.136268). The complex error was **0.013586**. Every three-level clock and exchange reading passed. The short-calibration-equivalent mixture of two flip rates missed all twelve readings, with a maximum error of 0.22161. [Per-reading scores](scores.csv)

| Reading after five contacts | Frozen real, imaginary | Simulated real, imaginary |
|---|---|---|
| Two-state clock | −0.078166, +0.136268 | −0.071406, +0.124483 |
| Three-level clock | +0.259281, −0.045308 | +0.253630, −0.050493 |
| Exchange | −0.087677, +0.146233 | −0.086608, +0.139994 |

The one- and two-contact reference fringes yielded θ=0.628051 radians and q=0.233742 from one million simulated binary measurements at each setting. The held homogeneous generator used θ=0.63 and q=0.24. For the missed doublet prediction the calibration’s first-order root-mean-square uncertainty was 0.00535 in complex norm. This one realized calibration missed the hard threshold even though the source family and installed clock operators were correctly specified. The two solver formulations agreed at the benchmark parameters to the registered numerical tolerance. Turning the signed drive off recovered both free phases and their difference. [Calibration counts](calibration_counts.csv) · [Numerical forecasts](predictions.csv) · [Controls](controls.csv)

The same pulse source acts on a doublet and an anharmonic three-level system. Transfer uses their supplied Hamiltonians, signed coupling ratio, preparation, specified action per contact and ideal tomography. It constrains the ability of a noisy short calibration to predict event-indexed readings. No absolute rate, physical duration or material action scale emerges in this experiment. [Protocol](protocol.md) · [Observed readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
