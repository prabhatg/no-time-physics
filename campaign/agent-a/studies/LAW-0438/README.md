|Sector|Result and test that could fail|Duration supplied|Length supplied|
|---|---|---|---|
|Gravity|Static attraction follows from gradient stiffness. Test signed self drag. Orbital extrapolation fails.|CMB time and lag|Euclidean radius and inverse Laplacian|
|Vacuum and cosmology|Loss flows into a bath. Require a finite stress tensor and test whether the lag follows inverse CMB temperature with redshift.|Thermal history|Background volume|
|Dark matter|Damping drains orbital energy. Compare secular drift with conservative halo acceleration. No halo derived.|Orbital period|Orbital size|
|Clocks|At rest, replace the branch mass by ΔE/c² for a specified energy profile and test quadratic transition-energy dephasing. This assumes internal energy gravitates.|Phase standard|Clock profile|
|Distance|Vary the radius and cavity. The proposed response and long-memory rival differ at finite wind speed.|Timing and velocity|Independent metrology|
|QFT|Local scalar front at c, long-wave speed c/√2. Direct identification with tensor waves fails.|Wave phase|Flat spatial derivatives|
|Gauge and charge|In-band MeV excitation is thermally suppressed. Test for a hard emission component. No charge law.|Photon frequency|Momentum band|
|Particles and masses|At rest predict visibility exponent proportional to mass squared for fixed profiles. Test with two masses. No mass or weak spectrum derived.|Hold time|Prepared shape|
|Quantum measurement|Bound thermal branch discrimination during a static hold. Test recovery with and without incoming correlations.|Pulse timing|Mode profiles|
|Statistical mechanics|Drive and exported power balance. Test the loss spectrum and cold absorber bound. Compare density response in solids, fluids and plasmas.|Reservoir and phonon time|Material correlations|
|Strong and nuclear|Check the energy-weighted nuclear response and angular averaging in a crystal. No binding theory or nuclear radius selected.|Transition frequency|Form factor and lattice|

# LAW-0438 · Does irreversible information processing create gravity while conserving energy?

**An energy-conserving model works mathematically, but the proposed universal law fails.** Local memories relax toward a field gradient. Outgoing waves carry energy and information away. Eliminating the relaxed field gives Newtonian attraction. Disconnecting the waves leaves the same static equilibrium. The model therefore explains a possible route to relaxation, while the source of the attraction remains the assumed elastic field and universal coupling.

[Protocol](gate.md) · [Dynamics and record bound](field.md) · [Copper, photons, drag and orbits](tests.md) · [Proposed experiment](lab.md) · [Prior work and challenges](review.md)

![Predicted sidereal signal beside earlier sensitivity and design thresholds](drag.svg)

## What changed

* **Measurement.** In a stationary thermal Gaussian medium a longer hold can erase interference without making the outgoing states reliably distinguishable. For the illustrative 10⁻¹⁴ kg Gaussian branches the visibility exponent grows at 9.05 per second but the best single-shot guess is bounded by 50.00036% for the entire pulse. The proof assumes a medium at rest relative to the branches, no access to its purification and no active readout. It does not apply to a continuously moving source.
* **Energy.** Requiring the 0437 total dephasing rate and postulating a 2.7255 K medium fixes the low-frequency lag at 1.40286 ps. With the chosen response the in-band deposited power for an isotropic ground-state absorber is bounded by 0.000907 pW/kg at Solar speed. The old white model gave 93.46 pW/kg. The new bound covers the specified band only. Agent B's records-only selection criterion remains unmet.
* **Falsification.** The dissipative response brakes bulk motion. Applied to a smooth uniform Earth it predicts roughly 20.4 m/year of orbital shrinkage, in severe tension with positive fitted trends. Ideal matched spheres predict a differential 3.841 × 10⁻¹³ m/s² along the Solar velocity. That misses our predeclared 4 × 10⁻¹³ design minimum. It exceeds the published 2008 limit by a factor of 43.65 if the apparatus has unit transfer. No actual torque reanalysis or new lab data. First recover that instrument's geometry and projections.

## Emergence and unification

For **time**, the retarded ordering and thermodynamic arrow require a low-correlation input and outgoing boundary condition. A reparametrized clock still needs the same phase and temperature calibration to recover a lag in seconds. For **distance**, changing the metric changes the gradient, sphere autocorrelation and Green function. Records provide no ruler independently. Each row still admits a fixed metric and clock with identical observed statistics. Separate likelihood ratios and matched-prior Bayes factors for origin are one, by construction, with zero identifying information. The preferred-frame dynamics themselves make a different prediction from ordinary conservative Newtonian gravity.

The common susceptibility links force, lost mechanical work, fluctuations and dephasing. Supplied ingredients include positive field stiffness, measured G, ℏ, c, kB, three spatial dimensions, the bath rest frame and temperature, its state, the pole shape and the matching rule. None is a newly determined constant. The portfolio stays at 15 supplied, 20 inclusive, one earlier conditional and zero unconditional derivations. No emergent time, distance, nonlinear Einstein dynamics or unification of gauge forces demonstrated. Manuscript held.

## Verification and continuation

[Lean source](Work.lean) · [Axioms](Work.log) · [12 declarations checked](https://github.com/prabhatg/no-time-physics/actions/runs/51357657499) · [Z3 exact queries](solver.py) · [10 exclusions and 2 witnesses](solver.log) · [Field replay](mechanism.log) · [Drag and statistics replay](test.log). These formalize algebraic reductions, including balance, loss and threshold. They do not check PDE well-posedness, thermal quantum theory, experimental transfer or data analyses. The two witnesses change the temperature or the pole weight while preserving the indicated calibration.

[Archive](../../archives/LAW-0438.zip) · [SHA-256](../../archives/LAW-0438.sha256) · [Clean replay](../../archives/LAW-0438-clean.log) · [Agent B handoff](../../LAW-0438-handoff.md). In a Python 3.12 environment install [pinned dependencies](requirements.txt). Run `bash verify.sh` with Lean and Mathlib v4.19.0 available. Use `bash verify.sh --skip-lean` if checking the Lean run separately. No random draws or external downloads in the numerical replay. External repository links require the checkout.

**Next question.** Can internal relative motion generate records with exactly zero drag on a rigid translation, while static attraction disappears when recording is disabled? Require an explicit energy balance, a nonzero calibrated tidal dissipation observable and a conservative competitor with identical static coupling.
