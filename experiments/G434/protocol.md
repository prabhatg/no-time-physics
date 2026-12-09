# G434 · A supported partition at fixed exterior mass

Compare signed changes of a static exterior accelerometer across stored heat fractions. Add a small known external ballast in controls to verify positive gravitational response.

## Selection and frozen rules

G433 returned 12/36 issued trials. The largest magnitude rival error on marked span was +0.036363636, with candidate error +4.4408921e-16 at its own worst case. Test whether the same partition changes a force observable outside the radius enclosing the supported source.

Under the imposed exterior mass boundary, a supported redistribution gives zero partition signal. A known ballast changes the acceleration with the sign of added mass. An uncompensated radiation-pressure source adds three times the pressure-volume change (converted to mass units) to the monopole after matching at pure radiation. An all-channel trial fails if an absolute signed residual exceeds 10⁻⁶ in any channel's displayed natural unit. Forecasts have positive sign for reading above the benchmark; raw residuals are forecast minus benchmark. The tolerance is below the percent-scale constitutive perturbations and above the chosen numerical truncation scales. Use every released setting, even if the rival and candidate coincide there. The first pure-radiation setting checks the shared pressure calibration; several experiments also have a null or matching symmetry control at zero drive, reversed order or static environment. The frozen table includes both orientations, all pressure fractions and the deliberately limited recorders. No stochastic draw is used. A full-denominator success count is the number of returned trials passing all channels divided by all issues. No reading is imputed on missing records.

## Instrument access

A static external accelerometer reads proper acceleration. The numerical reference uses the radial derivative of the independently supplied Schwarzschild lapse. Boundary mass conservation is a premise, and wall dynamics are not inferred.

A flat auxiliary telemetry link returns two packets after a prescribed two-way flight of 2 times its length in units c = 1. A late return is missed and fewer than two stored packets exhaust the finite record. These are instrument stress tests with intentionally varied budgets; their frequencies describe this enumeration. Every issuance, including calibration and null rows, is counted in records.csv. The telemetry link does not set the measured ruler span.

## Supplied physics and scales

Dimensionless test apparatus with c = G = 1 in the supplied exterior Schwarzschild metric (3+1, signature −+++). Lapse is normalized at infinity. The fixed monopole is M = 0.4 unless a ballast positive control is identified. At exterior areal radius 8+x the clocks compare to radius 13. Heat versus radiation at the same deposited energy 2.4 is prescribed; the zero energy row is a null control. Source volume 3 and effective isotropic virials pV/E = 1/3 for photons and 0.1 for stored heat are inputs. A compensating enclosure and negligible probe backreaction are assumed; microscopic support stresses and binding energy are unmodelled. The idealized mechanical pickoff reads the pressure without appreciable change to the prescribed source volume. The radiation calibration fixes the pressure-to-force gain (0.32 force units at the radiation endpoint) and stage compliance (stroke 0.224 at force 0.32). The independent ruler uses marks at zero and one known load. The underlying mechanical evaluator uses separate spring constants 14 and 11. Coordinates, rest marks, unit masses, potential, material couplings, ordered interventions, gate duration and synchronization to an exterior reference are supplied wherever used. The stage is static during clock exposure. Thermal shift parameter 0.06 and the spectral offsets in the fringe studies are supplied constitutive choices. The clock conversion uses radians; the simulation supplies calibrated angular frequencies 1.3 and 1.7 and an exterior gate 0.72 in its time unit. Canonical operations assume ℏ = 1. The displacement-loop axes are oscillator quadratures. One unit of coherent-state area produces 2 radians. None of these scales is recovered from counts. Coupled-pair trials use unit masses, unit grounding and unit coupling; single grounded modes use angular frequency 1.18. Only applicable ingredients enter each experiment.

## Independent calculation

The calibration-side closed form and the benchmark method for the specific primary exterior accel change channel are separately recorded in bench.py. The benchmark simulates the detector response or solves its governing equation as applicable. These are conditional synthetic observations. The signed raw outputs and all issued statuses are generated only after the forecast commit. A material tip or static marked ruler is scored independently of the clock where present. Restricted constants, small finite systems, and prescribed evolution prevent an inference of universal dynamics.

## Falsifier and selected follow-up

A held-out deviation exceeding the registered bound is a counterexample to the corresponding conditional transfer rule. An exterior null leaves local susceptibility unconstrained; probe visibility when opposite microscopic offsets coexist.
