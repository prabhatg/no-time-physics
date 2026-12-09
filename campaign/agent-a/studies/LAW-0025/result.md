# LAW-0025 · A third wall return predicts a fresh spin cohort

**Executed simulation with independent timing and position surveys.** A
spin-insensitive third-return commissioning cohort inferred route-II fraction
0.423343 +/- 0.003633 in an opaque mixture. The sealed generator later revealed
0.423864. Before held acquisition, the ordered-path rule predicted all-issued
signed spin X = -0.075381 at the fundamental and +0.840386 at the second
harmonic. Fresh cohorts measured -0.073933 and +0.844367.

| Rule | Primary Q, one fundamental X | 99% cutoff | Six spin coordinates Q | 99% cutoff |
|---|---:|---:|---:|---:|
| Third-return ordered paths | 0.0485 | 6.6349 | 7.4465 | 16.8119 |
| Fourth-return-only, all II | 196.41 | 6.6349 | 257.35 | 16.8119 |
| Fourth-return-only, all III | 92.35 | 6.6349 | 124.14 | 16.8119 |

The full 31-coordinate apparatus statistics were 34.54, 187589.92 and
98575.00 against the registered 99% cutoff 52.19. That large full-apparatus
separation partly includes held third-return records which the two
fourth-return-only rules deliberately ignore. The primary spin-only comparison
is the transfer test.

The zero-drive X control was +0.885967 and the largest absolute Y reading was
0.011633. Both fixed rivals also missed the second-harmonic X, while flexible
path-dependent phase rules remain viable. The test distinguishes the two
registered routes; it does not identify a general hidden wall process.

## Issued records and independent controls

The 20,000-shot commissioning record contained 7,842 II-gate records, 10,682
III-gate records, 895 detected outside both gates and 581 misses. Held
acquisition issued 260,000 trials in 14 independent cohorts and retained 5,958
misses: 3,525 spin, 896 third-return, 594 fourth-return and 943 ruler records.

The two pure paths reached the common fourth-return window on 9,254 and 9,233
of 10,000 issued trials. The separately calibrated terminal ruler accepted
9,152, 9,257 and 9,212 of 10,000 issued II, III and mixture trajectories. Both
registered indistinguishability controls passed. The independently implemented
trajectory integrator and analytic predictor agreed to better than 5e-9 rad
before the held run.

## Interpretation and limits

Routes II and III permute the same eight flight durations. They share terminal
time, endpoint, fourth return and stationary height distribution, yet their
third returns differ by 53.097 ms. That additional local record was sufficient
within the specified two-route family to predict a spin measurement on fresh
particles. Separate destructive cohorts and an imposed exchangeability
assumption connect the timer to the spin apparatus.

The simulator supplies Newtonian ballistic motion, a flat metric, laboratory
gravity, a 60 mm apex, the interval unit, a 2 m/s floor speed, gyro scale,
axial-gradient waveform, uniform drive phase, analyzer visibility and detector
laws. Seven ideal wall contacts redistribute kinetic energy without net ideal
wall work. Finite wall recoil, actuator work, heat, source backaction and reset
remain unmeasured. This study neither derives an absolute interval or length
nor fixes hbar, c or Newton's G. It tests one simulated local-record transfer
and supplies no laboratory evidence.

The initial held auditor used JSON key order when reconstructing raw cohort
labels and failed before scoring. Its post-reveal correction uses explicit key
names and changes no generated data or scientific decision. Cross-runtime
replay compares decompressed records and bounded floating-point arrays because
gzip container bytes and last numerical bits may vary by library build.

[Protocol](protocol.md) · [Forecast](forecast.json) · [All held counts](held.json)
· [Score](score.json) · [Independent apparatus](apparatus/apparatus.md) ·
[Audit correction](postfreeze-correction.md) · [Replay](replay.py)
