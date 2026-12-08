# G126 · Radar distance while the reflector turns

Light sent from home encounters the tagged carrier at its reversal after H layers. A finite counter on the carrier delays retransmission by a known number of layers while it returns. What half round-trip distance does home infer?

## Preparation, units and supplied structure

Clock A and clock B ride one tagged carrier on a flat, directed one-dimensional lattice. Each has a vacuum and two occupied spin states. Prepare one shared excitation, (|A+,B0〉+|A0,B+〉)/√2. The material angles at rest are 0.2 and 0.65 radians per layer, inherited from T58. At refinement f divide those angles by f and multiply the total layer count by f. Both clocks visit the same local cells. The finite carrier moves by zero or one site at each layer, reverses at the end mark, and stops at home. Its route, speed pattern, rest angles, direction-dependent momentum tags and initial coherence are supplied. A rest specimen uses a dwell counter. No external oscillator supplies a readout phase; a calibrated, number-conserving exchange analyzer defines the relative X and Y axes. Its band decoders and the work needed to switch direction or actively steer the internal state are ideal apparatus. No free-packet trajectory, mechanical recoil, gravitational source or autonomous carrier drive is derived.

## Frozen comparison

Launch at H−L, L=vH. A delay w shifts the apparent range by (w−floor(vw))/2. Count the outgoing and returning null links independently.

Adding half the wait as if the reflector remained at its apex fits every prompt echo.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in sites against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.4 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in turn.py.

[Coined-walk dispersion and spin bands](https://arxiv.org/abs/1811.04886)
