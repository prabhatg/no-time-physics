# T393 · A charge transfer triggers an interacting spin clock

## Question and frozen design

Does the baseline charge hopping calibration predict the signed spin-clock quadrature when a separately prepared single electron first fully transfers?

An interacting molecular bond carries independent one- and two-electron records on identically prepared dimers. Each spin hops with matrix element −t, t=t₀−αx, double occupancy costs U, and a marked free bond can move against a spring. A terminal Ramsey analyzer couples the selected singlet and zero-energy parallel-spin triplet to read their signed coherence. Charge-transfer contacts set the readout event in clock runs. Different particle-number preparations are subensembles with the same apparatus parameters. Auxiliary charge triggers, singlet–triplet gap, hopping and marked span are saved for cross-checks. For a spin-triplet mechanical preparation the auxiliary gap is the available spectroscopic singlet–triplet splitting at the given span.

The candidate uses the exact interacting singlet gap and the one-electron trigger. The rival extrapolates the reference-measured exchange gap by the second-order strong-coupling scaling t²/U. The shared calibration is in calibration.json. The source preparation parameters live in source.json for the benchmark only. The forecast uses the public instrument readings and operations in cases.json. The frozen numerical predictions for every issued case are in forecasts.json. Calibration, tolerance, controls and outputs were committed before running the evaluator.

## Readout, boundaries and controls

One counter supplies the first complete site-to-site transfer event on a charge dimer. The other reads the singlet/triplet Ramsey Y on its prepared material twin. The reported value is the second reading at the trigger, giving a dimensionless clock comparison. The signed residual is forecast minus benchmark, in polarization. The tolerance is 0.01 in this unit, an absolute discrimination threshold chosen to resolve percent-level effects. Any valid held-out row above tolerance falsifies transfer across this registered set. All preparations are deterministic ensemble configurations. Their Born probabilities model ideal ensemble measurements. They do not carry finite-shot sampling errors.

The path needs one transaction per contact plus one terminal return. A unit with fewer available transactions misses return. The recorder needs one free slot after return. Both failure channels retain an issued row and blank numerical measurement. The zero and active controls have full budgets. Missing readings are never assigned a physical zero.

The controls include an undisturbed configuration, changing sign or magnitude of strain, interaction or load, and one of each finite readout failure. For the spatial scores the spring marks and known-force standard are independent of both clock instruments.

## Established benchmark, independent calculation and scope

The candidate eliminates the singlet sector analytically, diagonalizing the 2×2 covalent/double-occupancy block with energies (U±sqrt(U²+16t²))/2. A bisection solves kx−F+8αt/sqrt(U²+16t²)=0 for the loaded singlet. The independent apparatus constructs the six-dimensional two-fermion Fock matrix by creation/annihilation with anticommutation signs. A marked tip settles at a force root using the Hellmann–Feynman derivative. A separate one-electron propagation locates the first zero of the localized amplitude. A refinement replaces forces by centered energy differences, the charge propagator by a matrix exponential, and the many-body propagator by spectral phases. The two-site Hubbard Hamiltonian, fermion statistics, U, ordered preparation/trigger, common Hamiltonian evolution parameter and ℏ=1 are inputs. The source prescribes hopping linear in displacement, a Hookean spring, two marked endpoint coordinates and a length scale. Static force balance is a Born–Oppenheimer assumption. External bath relaxation or transport is not simulated. No c, G or independently derived universal action scale enters. This is a synthetic model-class comparison. External clock synchronization, universal gravitational dynamics and laboratory verification are open. An experiment that would overturn the proposed rule is an interaction scan where the exact and independently measured spin records disagree at the measured charge trigger.

Run `sh replay.sh` and inspect readings.csv, scores.json and figure.svg. The original signed residuals, including falsifications, are retained.
