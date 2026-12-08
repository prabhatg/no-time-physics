# T58 · Do two rest-calibrated clocks agree in motion?

At 24 sites in 40 layers the two bands gave rest-normalized rates 0.796941 and 0.759851. Both gave 1 at rest, and the Lorentz benchmark at this velocity is 0.8. The shared local walk and rest calibration alone did not enforce material-independent rates at these lattice scales.

An exploratory follow-up divided both coin angles by 2, 4 and 8 while holding velocity fixed and reselecting momentum. At one eighth of the original angles the rates were 0.799953 and 0.799503. This is a small-angle convergence test using ideal readouts. It was added after the primary score. [Refinement data](refinement.csv) · [Code](refinement.py)

## What was tested

Place a calibrated carrier and an ideal local phase reference at two lattice events separated by 40 layers and integer x. Prepare the band momentum for group speed x/40. Interrogate phases along integer event joins and resolve the branch with consecutive local phase increments. Normalize (ω−kv) by rest m. Compare two materials at the same v and the Lorentz rate sqrt(1−v²). A universal Lorentz clock gives equal rest-normalized rates for both materials.

The separate forecast and simulated instrument agreed on 8 of 8 frozen cases within 1e-10 rest-normalized phase rate. The maximum absolute error was 7.77e-16. The largest rival discrepancy was 0.0401489 on case 8, where the instrument read 0.759851 and the competing rule gave 0.8. These are deterministic model comparisons. A phase reference and a uniform plane wave are supplied. Local intermediate phase increments resolve wrapping. The source clock is a carrier-to-reference measurement.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
