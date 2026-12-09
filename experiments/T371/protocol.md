# T371 · Can reversing a thermal clock shift isolate the common rate?

Prepare opposite linear thermal sensitivities on two transition settings, holding piston position and reference fixed. Split the two readings into mean and half-difference.

## Selection and frozen rules

T370 returned 12/36 issued trials. The largest magnitude rival error on ramsey rate was -0.04600021, with candidate error -0.047027852 at its own worst case. If the two clock rates split with correct stage, phase and length, reverse the thermal susceptibility of the transition while retaining the exterior reference and force calibration.

The mean restores the mechanical clock's lapse. Maximal individual species disagreement changes sign under sensitivity reversal. An even thermal susceptibility agrees at zero stored heat but shifts the mean and suppresses the odd component. An all-channel trial fails if an absolute signed residual exceeds 10⁻⁶ in any channel's displayed natural unit. Forecasts have positive sign for reading above the benchmark; raw residuals are forecast minus benchmark. The tolerance is below the percent-scale constitutive perturbations and above the chosen numerical truncation scales. Use every released setting, even if the rival and candidate coincide there. The first pure-radiation setting checks the shared pressure calibration; several experiments also have a null or matching symmetry control at zero drive, reversed order or static environment. The frozen table includes both orientations, all pressure fractions and the deliberately limited recorders. No stochastic draw is used. A full-denominator success count is the number of returned trials passing all channels divided by all issues. No reading is imputed on missing records.

## Instrument access

Only analyzer populations and the exterior phase reference enter each clock reading. Pairing uses the registered preparation setting.

A flat auxiliary telemetry link returns two packets after a prescribed two-way flight of 2 times its length in units c = 1. A late return is missed and fewer than two stored packets exhaust the finite record. These are instrument stress tests with intentionally varied budgets; their frequencies describe this enumeration. Every issuance, including calibration and null rows, is counted in records.csv. The telemetry link does not set the measured ruler span.

## Supplied physics and scales

Dimensionless test apparatus with c = G = 1 in the supplied exterior Schwarzschild metric (3+1, signature −+++). Lapse is normalized at infinity. The fixed monopole is M = 0.4 unless a ballast positive control is identified. At exterior areal radius 8+x the clocks compare to radius 13. Heat versus radiation at the same deposited energy 2.4 is prescribed; the zero energy row is a null control. Source volume 3 and effective isotropic virials pV/E = 1/3 for photons and 0.1 for stored heat are inputs. A compensating enclosure and negligible probe backreaction are assumed; microscopic support stresses and binding energy are unmodelled. The idealized mechanical pickoff reads the pressure without appreciable change to the prescribed source volume. The radiation calibration fixes the pressure-to-force gain (0.32 force units at the radiation endpoint) and stage compliance (stroke 0.224 at force 0.32). The independent ruler uses marks at zero and one known load. The underlying mechanical evaluator uses separate spring constants 14 and 11. Coordinates, rest marks, unit masses, potential, material couplings, ordered interventions, gate duration and synchronization to an exterior reference are supplied wherever used. The stage is static during clock exposure. Thermal shift parameter 0.06 and the spectral offsets in the fringe studies are supplied constitutive choices. The clock conversion uses radians; the simulation supplies calibrated angular frequencies 1.3 and 1.7 and an exterior gate 0.72 in its time unit. Canonical operations assume ℏ = 1. The displacement-loop axes are oscillator quadratures. One unit of coherent-state area produces 2 radians. None of these scales is recovered from counts. Coupled-pair trials use unit masses, unit grounding and unit coupling; single grounded modes use angular frequency 1.18. Only applicable ingredients enter each experiment.

## Independent calculation

The calibration-side closed form and the benchmark method for the specific primary odd rate channel are separately recorded in bench.py. The benchmark simulates the detector response or solves its governing equation as applicable. These are conditional synthetic observations. The signed raw outputs and all issued statuses are generated only after the forecast commit. A material tip or static marked ruler is scored independently of the clock where present. Restricted constants, small finite systems, and prescribed evolution prevent an inference of universal dynamics.

## Falsifier and selected follow-up

A held-out deviation exceeding the registered bound is a counterexample to the corresponding conditional transfer rule. Ask if identical mean clock shifts guarantee the same interferometer visibility for an unresolved two-site ensemble.
