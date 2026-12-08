# G99 · Two observers reconstruct signed radar intervals, with a conformal ambiguity

A stationary observer and a second observer moving at 0.6c used separate cavity clocks to label five reflecting markers. Two calibration pulses fixed the relative Doppler factor at 2. From A’s local null-leg counts alone, the affine rule predicted **all ten of B’s oriented stamps exactly**, including cases where the same marker lies on opposite sides of the observers. The square interval between markers P and Q was +16 tile² on both observers, while P to Z was −64 tile². All five signed intervals agreed with the independent flat chart. [Local stamps](stamps.csv) · [Intervals](intervals.csv) · [Figure](figure.svg)

| Marker pair | A interval (tile²) | B interval (tile²) | B with the return-delay control |
|---|---:|---:|---:|
| PQ | +16 | +16 | +16 |
| PR | 0 | 0 | −2.25 |
| PZ | −64 | −64 | −64 |
| QS | +16 | +16 | +16 |
| RZ | −128 | −128 | −140.25 |

The G92 independent one-tile standards give three A ticks and two B ticks per proper tile-light-time. The two calibration beacons, emitted at A ticks 6 and 18, reached B at ticks 8 and 24. Their slope in the separate units fixes λ=2. In A's oriented null labels the B prediction is U_B=λ U_A and V_B=V_A/λ. Consequently the product ΔU ΔV is invariant, with timelike differences positive. The labels come from where positive- and negative-direction rays intersect the moving station; their order can switch. The comparator explicitly propagates each station's light between its moving base and contracted mirror, then counts completed returns to the base at the ray intersections. Each selected event lands exactly on a clock return. [Standards](G92_standards.csv) · [Calibration](doppler.csv) · [Forecast](forecast.csv)

A second B instrument introduces one local tick of latency on returns beyond register 26. It agrees on the two calibration signals. It changes PR from a null interval to −9/4 tile² under the scorer’s convention that a zero-range coincidence at R stamps the delayed return in the V column. The noncoincident received stamp at P itself shifts from 32 to 33 ticks regardless of that tie convention. Thus a ruler and a calibration on a short exchange alone cannot certify the affine extension of all later readings.

There is also an exact ambiguity with ideal detectors. In a second transparent chart, Ω=2 on a narrow strip about x=8 between t=16 and 20 and Ω=1 elsewhere. Multiplication of the Lorentz metric by Ω² keeps its null trajectories. Neither observing cavity enters the active strip; the two clocks and all their radar records are therefore identical. A supported material clock at x=8 from P to Q accumulates **8** proper units in that patch and **4** in the flat chart. This difference applies to a specified stationary path, not an asserted geodesic interval in the altered spacetime. [Supported durations](conformal.csv)

The adopted null geometry, moving rigid cavities, prescribed contraction, transparent propagation and clock response to the supplied conformal metric enter the simulator. The result shows which interval statements follow from those assumptions and which remain ambiguous from these observations. All 23 exact checks passed, and clean replay reproduced every output byte for byte. [Checks](checks.csv) · [Replay](README.md)
