# LAW-0025 independent software apparatus

This apparatus implements two eight-flight ballistic schedules from the public T585 follow-up. Route II has long flights at positions 2, 4 and 6. Route III has long flights at 2, 3 and 7. They have the same total duration, terminal velocity, terminal position and fourth-return time. Their third returns differ by 0.24 supplied periods, 53.0972 ms under the registered constants.

The program is independent of the forecast implementation. It advances each parabolic flight in 4,096 midpoint steps, draws a uniform field phase per issued spin and applies a detector-level projection. A sealed route-II probability in [0.2, 0.8], a 256-bit pseudorandom seed and a 256-bit salt are committed by the exact configuration-file SHA-256 before commissioning. Independent keyed random streams isolate route selection, timer resolution, spin projection and detector loss in every cohort.

## Public commissioning contract

One separate destructive cohort issues 20,000 particles from the opaque M2 mixture to a third-return timer. The timer has two ±10 ms gates centered at 3.00P and 3.24P, 5 ms Gaussian resolution and 0.97 detection efficiency. Its public aggregate schema is:

```json
{"third_return":[{"route":"M2","gate_II":0,"gate_III":0,"outside":0,"miss":0,"issued":20000}]}
```

The aggregate, one symbol per issued particle in deterministic gzip, raw and summary hashes, apparatus hash and sealed-configuration hash are released before forecasting. The configuration remains sealed. The gate counts allow a predictor to infer the route mixture after correcting cross-gate leakage. No spin, fourth-return or ruler outcome is generated at commissioning.

## Held contract

After a public forecast freeze, a separate invocation may issue these untouched cohorts:

- 30,000 M2 spin preparations for each harmonic 0, 1 and 2 and each signed X/Y axis, including every missed read
- 10,000 third-return trials for each of II, III and M2
- 10,000 fourth-return trials for each pure route, using the same ±10 ms window at 4.12P
- 10,000 terminal-ruler trials for II, III and M2 around 2.950 m ± 0.010 m

The held output contains 260,000 issued records in 14 cohorts. The spin analyzer has visibility 0.90 and detection efficiency 0.98. Timer and ruler efficiencies are 0.97. Ruler blur is 5 mm. The fourth-return and endpoint readings are null controls because the two pure schedules agree there. Harmonic zero and signed Y are instrument controls. Harmonic two tests transfer and can be less discriminating than the registered fundamental.

## Supplied physics and missing resources

The generator supplies a flat laboratory metric, Newtonian gravity 9.80665 m/s², surveyed apex 0.060 m, total floor speed 2.000 m/s, ideal redirects, gyro magnitude 1.83247×10⁸ rad s⁻¹ T⁻¹, gradient 0.76077 µT/m, an external RF period and a prepared transverse spin. These define the clock and spatial units. Absolute ℏ, c and Newton's G are not inferred. The gradient symbol is unrelated to Newton's G.

The seven-contact ledger records signed momentum and kinetic-energy redistribution per unit particle mass. Ideal redirects preserve total kinetic energy. Finite deflector recoil, actuator work, heating, spin backaction, detector erasure and reset energy lie outside this apparatus and remain required for a physical implementation. Separate destructive cohorts assume exchangeability and do not establish a complete same-particle trajectory history.

Run `python apparatus.py initialize sealed.json commitment.json` once. Only after the commitment exists, run `python apparatus.py commissioning sealed.json commissioning-output`. Held acquisition is `python apparatus.py held sealed.json held-output` and must wait for the public numerical forecast. `verify_apparatus.py` independently recounts raw symbols and reconstructs mechanics. `wall_ledger.py` emits the signed contact ledger.
