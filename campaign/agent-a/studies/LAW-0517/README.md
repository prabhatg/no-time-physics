# LAW-0517 · Can a clock made of quantum records explain the DESI expansion signal?

|Sector|Prediction or test that could fail|Outcome at the frozen calibration|
|---|---|---|
|Gravity|Add the record stress to the same cold mass. Measure the sign of relative acceleration|The extra active density is negative, giving outward relative acceleration. A timed fluid has exactly the same sign and magnitude|
|Cosmology and vacuum|Test the fixed crossing at redshift .431 against each recalibrated distance sample|DESI favors the curve, DES-Dovekie is nearly tied and Unite favors constant Λ|
|Time|Compare scrambled-phase two-ion parity after .8 s with the count prediction|Measured fringes survive. Independent ticks predict a 0.557 ns decay time|
|Distance|Free the BAO ruler and ask whether shape still rejects Λ at .01|Directional p=.0198 with 80.4% power, below the required sensitivity|
|Quantum fields and waves|Check subhorizon modes at the crossing and the two-mode response product of LAW-0510|Negative gradient coefficient. The control remains one versus 1.18478 for changed stiffness|
|Gauge and charge|Does a tick change any charge commuting with the probe Hamiltonian? Test populations with a charge-resolving readout|Exactly zero under the assumed symmetry. Random tick times preserve the full charge distribution|
|Particles and inertia|Localize cold particles in individual cells and demand the homogeneous energy|Rest energy must be at most .790 meV today in that interpretation. Fluctuations create a further deficit|
|Strong and nuclear|Compare equal-energy nuclear substates and a split pair in one ion, with populations monitored|Zero intrinsic decay at degeneracy, quadratic at small splitting. A change of color representation by a neutral singlet update fails the spectator test|
|Quantum measurement|Try implementing the assigned fraction with a fixed click detector on finitely many states|Perfect discrimination of nonorthogonal inputs would be required|
|Statistical mechanics|Vary the occupied volume at fixed mass. Check the bulk modulus independently by volume work|Clumping lowers stored energy. The local fluid is unstable|
|Dark matter|Check the energy per unit cold mass under dilution|Interaction energy peaks per volume at equal weights. Its ratio to cold mass continues to increase. Dark abundance is an input|
|Materials, fluids and plasma|Apply echo pulses to the same transition in different traps. Check whether longer decoupling trains restore lost contrast|Independent increments cannot be refocused. Long trapped-ion memory also contradicts this mechanism|

**Decision — reject this model.** The energy tied to the proposed records can bend the expansion curve in the observed direction. At the same energy scale, the independent clock updates destroy measured phase coherence. Even a perfectly correlated clock would leave a separate instability in the proposed dark fluid. No evidence here establishes emergent time, distance or a unified theory. Keep the manuscript on hold.

![Effective equation of state crossing minus one at redshift 0.431 and opposite fit preferences of DESI and Unite](test.svg)

**The most reusable result is a restriction on an entire class of theories.** Let conserved particles of positive rest energy m have number density n and a smooth extra energy density X(n). If the effective component crosses w = −1 with positive slope as the universe expands, the combined adiabatic sound speed squared must be negative there. This assumes a single local pressure determined by density. An additional independent state variable, shear or nonlocal stress needs its own analysis. [Derivation and scope](physics.md) · [Lean proof](Work.lean).

**Why the surveys disagree about this curve.** We fixed the model using early-universe geometry, with no DESI fit. For 13 DESI ratios its χ² is 9.59 against 20.02 for fixed Λ. But the predicted supernova shape costs an extra 14.52 on Unite. Its projection toward Λ would be this extreme or more with probability .000030 under the frozen model. This is a conditional comparison of two specified curves. The literature's evolving dark-energy fits have more freedom. The old calibration was excluded and the two overlapping samples were scored separately. [Data, power and stress tests](geometry.md).

**Why the clock test is decisive.** A single scale gives the update interval 0.285 ps and fixes the variance of the phase. Two ions are enough to reject the independent counts. Sharing almost every tick evades this particular test but is an additional assumption that the expansion curve cannot measure. [Laboratory comparison](lab.md).

## Reproduction and continuation

The [prediction record](gate.md) was [committed before the new scores](https://github.com/prabhatg/no-time-physics/commit/acd647b09d2697f31c42443eb774db76d4e08846). Previous summaries were known. This is retrospective. Gate 1 fails, ending explanatory credit. Gates 2 and 3 below that point are independent falsification checks. No rescue fit was made.

- [Independent challenges, earlier work, inputs and replay commands](audit.md)
- [Geometry log](geometry.log), [independent integration](acoustic_review.log), [ruler test](ruler_review.log), [volume test](physical_check.log) and [laboratory log](lab.log)
- [Kernel output](Work.log), [SMT queries](checks.smt2), [solver results](checks.log), [manifest](MANIFEST.sha256) and [archive](../../archives/LAW-0517.zip)
- [Next experiment](../../LAW-0517-handoff.md) — test whether an additional dynamical variable can separate the gravitational response from the expansion using measurements of growth. Do not refit this clock.
