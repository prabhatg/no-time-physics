# T117 · Two material clock spectra after elastic recoil

All 18 held clock predictions passed the registered 0.01 complex-error limit. On the west ring at slice 15 the three-level ladder gave (0.186449, 0.418832). The forecast was (0.185124, 0.419660), an error of 0.001563. This was the largest error across the doublet, ladder and signed exchange. Assigning each clock the laboratory duration failed all 18 cases, with a maximum error of 1.46613.

The two clocks read the same tagged body across elastic collisions. Reflection sends the tag along the other particle’s outgoing ray. The flight segments on that history contribute proper phase at different rates. The frozen census predicted the ensemble readings while supplying neither a realized sequence of tag collisions nor a realized proper duration. The prediction does use the prepared geometry, the rest spectra and the Minkowski flight law. The readout is on laboratory slices, so these measurements address transport to a synchronized sampling surface.

[All scored observations](observations.csv) · [Unconditional population records](raw-moments.csv) · [Finite launch blocks](raw-blocks.csv)

![Maximum forecast errors by observable](figure.svg)

## Calibration and numerical uncertainty

The common short-contact record contains 26,304 reflections among 65,536 launches, giving p = 0.401367 with estimated binomial standard error 0.001915. Every prediction uses the measured p. The held population comparisons use exactly integrated probabilities, so the registered errors compare predictions to a fully specified simulation. The Monte Carlo data provide a separate numerical check. Each condition used 32,768 launches. The largest absolute discrepancy between the two exact benchmark formulations was 5.12e-16. The largest difference between the pathwise and exact unconditional Fourier moment was 0.00942. Monte Carlo numbers do not set the primary pass/fail criterion. The rest spectra, external coordinate time and energy-to-frequency scale, flat metric and material collision rule are assumed inputs across B37. These experiments do not determine an absolute time or length scale.

[Short calibration](short-contact.csv) · [Actual forecasts](predictions.json) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)

## Next test

Use two-contact local records to predict both instruments in a gas with distinguishable scattering types.
