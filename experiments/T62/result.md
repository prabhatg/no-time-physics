# T62 · A joint reading from two finite clocks after a turn

At speed 0.6 and refinement 8, a sudden turn gave a bright probability of 0.579127 and visibility 0.796096. Local band-preserving steering gave 0.806658 and unit visibility. Both devices reached the same reunion. The two quadratures measure their relative coherence; a single reunion cannot supply two independent absolute clock readings.

A post-primary control propagated two separately prepared three-level clocks through all nine joint states. At fixed relative preparation phase, the two-quadrature exchange signal per launch was half the primary signal. Conditioning on the one-excitation sector recovered both quadratures. The double-excitation sector accounted for one quarter of launches. Independent random preparation phases erased the ensemble signal. The supplement has its own frozen Git revision and 16 cases. [Control protocol](product/protocol.md) · [Full tensor-product readings](product/results.csv)

## Comparison

Can the two co-moving clocks interfere at home after a material-blind sudden reversal? Compare unchanged spin at the turn with a local steering gate which maps each incoming band to its outgoing counterpart. Retain both bands. Apply the two-material band transfer matrices separately, then interfere the occupied-A and occupied-B amplitudes in both output bands. Read P_X=(1+Re z)/2, where z is twice their spinor inner product. Independently propagate the full four-component state through each local contact and count both X and Y output ports.

A single Lorentz proper interval keeps unit contrast and predicts z=exp(i 9√(1−v²)) after the same rest calibration. The maximum absolute forecast error across 24 registered cases was 2e-13 bright probability. The largest rival error was 0.225048 in case 23, with observed 0.579127 and rival 0.804176.

## Interpretation

Clock A and clock B ride one tagged carrier on a flat, directed one-dimensional lattice. Each has a vacuum and two occupied spin states. Prepare one shared excitation, (|A+,B0〉+|A0,B+〉)/√2. The material angles at rest are 0.2 and 0.65 radians per layer, inherited from T58. At refinement f divide those angles by f and multiply the total layer count by f. Both clocks visit the same local cells. The finite carrier moves by zero or one site at each layer, reverses at the end mark, and stops at home. Its route, speed pattern, rest angles, direction-dependent momentum tags and initial coherence are supplied. A rest specimen uses a dwell counter. No external oscillator supplies a readout phase; a calibrated, number-conserving exchange analyzer defines the relative X and Y axes. Its band decoders and the work needed to switch direction or actively steer the internal state are ideal apparatus. No free-packet trajectory, mechanical recoil, gravitational source or autonomous carrier drive is derived.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
