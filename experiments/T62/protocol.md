# T62 · A joint reading from two finite clocks after a turn

Can the two co-moving clocks interfere at home after a material-blind sudden reversal? Compare unchanged spin at the turn with a local steering gate which maps each incoming band to its outgoing counterpart. Retain both bands.

## Preparation, units and supplied structure

Clock A and clock B ride one tagged carrier on a flat, directed one-dimensional lattice. Each has a vacuum and two occupied spin states. Prepare one shared excitation, (|A+,B0〉+|A0,B+〉)/√2. The material angles at rest are 0.2 and 0.65 radians per layer, inherited from T58. At refinement f divide those angles by f and multiply the total layer count by f. Both clocks visit the same local cells. The finite carrier moves by zero or one site at each layer, reverses at the end mark, and stops at home. Its route, speed pattern, rest angles, direction-dependent momentum tags and initial coherence are supplied. A rest specimen uses a dwell counter. No external oscillator supplies a readout phase; a calibrated, number-conserving exchange analyzer defines the relative X and Y axes. Its band decoders and the work needed to switch direction or actively steer the internal state are ideal apparatus. No free-packet trajectory, mechanical recoil, gravitational source or autonomous carrier drive is derived.

## Frozen comparison

Apply the two-material band transfer matrices separately, then interfere the occupied-A and occupied-B amplitudes in both output bands. Read P_X=(1+Re z)/2, where z is twice their spinor inner product. Independently propagate the full four-component state through each local contact and count both X and Y output ports.

A single Lorentz proper interval keeps unit contrast and predicts z=exp(i 9√(1−v²)) after the same rest calibration.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in bright probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.01 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in turn.py.

[Coined-walk dispersion and spin bands](https://arxiv.org/abs/1811.04886)
