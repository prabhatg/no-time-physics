# G127 · One reunion and two shorter round trips

Compare one large and two short excursions at fixed total layers, speed magnitude and endpoints. At each turnaround keep the full two-clock joint state. Change the local reversal without changing the total coasting distance.

## Preparation, units and supplied structure

Clock A and clock B ride one tagged carrier on a flat, directed one-dimensional lattice. Each has a vacuum and two occupied spin states. Prepare one shared excitation, (|A+,B0〉+|A0,B+〉)/√2. The material angles at rest are 0.2 and 0.65 radians per layer, inherited from T58. At refinement f divide those angles by f and multiply the total layer count by f. Both clocks visit the same local cells. The finite carrier moves by zero or one site at each layer, reverses at the end mark, and stops at home. Its route, speed pattern, rest angles, direction-dependent momentum tags and initial coherence are supplied. A rest specimen uses a dwell counter. No external oscillator supplies a readout phase; a calibrated, number-conserving exchange analyzer defines the relative X and Y axes. Its band decoders and the work needed to switch direction or actively steer the internal state are ideal apparatus. No free-packet trajectory, mechanical recoil, gravitational source or autonomous carrier drive is derived.

## Frozen comparison

Compose the ordered coast and turn operators. Read |z_laps−z_one| from the two quadrature measurements on separate identically prepared ensembles.

A reading that depends only on integrated proper duration predicts zero for both routes.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in complex-coherence separation against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.03 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in turn.py.

[Coined-walk dispersion and spin bands](https://arxiv.org/abs/1811.04886)
