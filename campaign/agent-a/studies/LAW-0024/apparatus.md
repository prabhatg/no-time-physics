# LAW-0024 forward apparatus and record conventions

This illustrative simulation supplies a known trajectory family, terrestrial acceleration, magnetic coupling, a rotating phase reference, reference clocks, transfer functions and ruler. It reports no neutron-beam measurements. There is one intervention, reordering the flight durations at fixed ensemble endpoints. A third population M privately mixes the two orders, independently for every issued trial and sampler. A fourth-return calibration of M is the sole input that identifies its mixing weight for the forecast.

## Observables and independence

* The ideal wall deflector preserves the 2.0 m/s norm of the floor velocity. For flight duration D the outgoing vertical speed is gD/2 and the positive horizontal speed is the complementary component. At the next contact a programmed impulse redistributes the specific kinetic energy between components with zero total kinetic energy change. The wall takes the opposite momentum. The ideal drive, phase clock, assignments, uniform 50 µT carrier removal and wall routing are supplied. Coil power, trigger/reset heat, source recoil and receiver costs have no independently calibrated records here.
* The independent wall clock starts every trajectory at the floor. The force law gives the next return. Gaussian event timing resolution is 5 ms. Two disjoint windows cover ±10 ms around the distinct scheduled fourth-return times at 0.9646 and 0.9115 s. Detection is independent with efficiency .97. The trial's possible records are gate I, gate II, detected outside, and missing. The separate M calibration contains 20,000 shots. The held fourth-return cohorts contain 10,000 per population.
* A separate terminal-position sampler uses a surveyed 2.950 m fiducial and ±0.010 m acceptance, Gaussian encoder width .005 m and .97 detection. It records below, in gate, above or missing per 10,000 issued in each population. Nominal central offsets vanish for the detector calibrations. The constructed histories predict the same horizontal displacement because each flight contributes the same displacement for a given duration. The synthetic ruler probes that equality with independent detection noise.
* The magnetic device measures a signed transverse spin projection in a rotating frame. For filter 1 or 2, 2,048 midpoint state updates per flight integrate height times the corresponding sine/cosine drive. Each issued particle draws an independent uniform drive phase. The two resulting coefficient projections give its phase, a Born draw produces a signed analyzer result at visibility .90, and a separate detection draw at efficiency .98 records that sign or a miss. Filter 0 has no gradient. Detector cohorts use 20,000 issued per axis, harmonic and population. Positive X/Y mean positive cos/sin of accumulated phase. The public program implements no Bessel or Gaussian phase-averaging rule.
* A detected wall contact terminates the tagged neutron. Calibration, held wall time, terminal position and spin use fresh particles and disjoint named pseudorandom streams. Individual trajectory and drive-phase streams are independent of their outcome/detection streams. The study transfers an ensemble distribution between cohorts. Loss, route-specific efficiency changes, unmeasured trajectories and uncertain dynamics at a physical wall would need independent control in an acquisition.

## Commitment and replay

The SHA-256 digest in calibrate-provenance.json covers the exact unrevealed UTF-8 JSON file, including its final newline. It seals the mixture fraction as integer millionths in [200000,800000], a random 256-bit seed, and a random 256-bit salt. The configuration was created once, and the calibration and held modes use distinct random namespaces. No held mode is needed to produce the prospective calibration. After forecast freeze, config.json can be disclosed and used identically in both modes.

From this directory run the following with Python 3 and the standard library. Run the held-generation line only after the public forecast freeze.

```sh
python -B apparatus.py calibrate config.json /tmp/law24-replay
python -B apparatus.py held config.json /tmp/law24-replay
python -B verify_apparatus.py calibrate /tmp/law24-replay --config config.json
python -B verify_apparatus.py held /tmp/law24-replay --config config.json
```

Each raw TSV line is a cohort label, a tab and the outcomes in issued order. A question mark denotes every miss. Spin uses + and − (ASCII minus), timing uses A/B/O for gates I/II/outside, and position uses L/C/H for below/in/above gate. The per-issued counts are sufficient for the published categorical tests. The audit independently integrates the exact quadratic parabolas by parts, reconstructs every count from raw records, checks hashes and recomputes all random records in a temporary directory. Uncompressed hashes make replay portable across gzip implementations. No event tags or simulated microscopic truth are used as forecast inputs.

The signed seven-contact impulse and work ledger is reproduced with `python -B wall_ledger.py > wall-ledger.json`. Signs refer to the neutron, and each contact imparts the opposite impulse to its deflector. Each flight starts and ends at zero gravitational potential. Internal-wall work vanishes in the ideal stationary, infinite-inertia limit. An actual field or wall has its own recoil and drive work; neither has a measured dissipation record in this simulation. The ledger starts immediately after launch and ends immediately before terminal capture.
