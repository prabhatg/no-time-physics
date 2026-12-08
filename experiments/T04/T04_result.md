# T04 · What makes a stationary quantum record act as a clock?

In two preparations with precisely the same total energy and identical individual clock and signal states, one clock readout revealed an 89.06% signal fringe in the coherent preparation and zero in the dephased one. Energy conservation and stationarity alone do not specify a clock. The correlations prepared between the reader and the signal matter.

For each preparation we generated a table of joint measurement probabilities from one stationary density matrix. Each clock had 32 equally probable phase readings. In the coherent preparation, clock A and clock B differed in what signal they could follow.

| Signal and clock hardware | Clock A visibility | Clock B visibility |
|---|---:|---:|
| Unit signal gap, B has even energies | 89.06% | 0.00% |
| Double signal gap, B has even energies | 80.27% | 97.95% |
| Unit signal gap, energy 7 added to B | 91.02% | 35.91% |
| Double signal gap, energy 7 added to B | 83.52% | 81.81% |

Changing the allowed energies prepares a different joint state. The modification tests a predicted response across preparations rather than changing one reader after the signal is prepared. Dephasing reduced all eight visibilities to zero, preserving the energy distribution and every system's individual marginal.

## Why the prediction works

At fixed total energy and fixed spectator energy, signal coherences at energy gap g can only pair amplitudes whose reader energies differ by g. Their sum gives the signal coherence at phase zero. The phase readout multiplies this by exp(−igθ). A reader with only even energies has identical phase effects at θ and θ+π. It cannot resolve the unit-gap coherence. Adding level 7 provides pairs separated by one energy unit. A direct density-matrix construction and an independent sum over energy pairs agreed, as did a conventional signal evolving from each reader's zero-phase conditional state. The largest recorded absolute residual was below 6.3×10⁻¹⁶ across 512 readouts. See checks.csv and outcomes.csv.

## What this establishes

An internal readout can order conditional quantum predictions without evolving the overall state in an external time variable. A sharp global energy, by itself, is insufficient to recover those predictions. This finite model supplies the spectra, total-energy sector, phases, readout operators, Born rule and the shared preparation. It has no material mechanism for preparing the reference phase, no irreversible sequence of measurements, no clock rate in seconds, and no spacetime or gravitational dynamics. Standard time-parameterized quantum mechanics reproduces the conditional curve at every tested phase once its initial conditional state is specified.

The stationary-observables approach is an established benchmark. The comparison here isolates how access to different energy gaps affects two concrete readers sharing a signal. A next discriminating test is to replace the prepared coherent amplitudes with locally generated correlations in a finite source and compare the readers after that source separates. [Page and Wootters (1983)](https://doi.org/10.1103/PhysRevD.27.2885)
