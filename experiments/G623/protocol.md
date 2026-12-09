# G623 · Can a calibrated material scale resolve source travel before a falling pair meets its gate

**Question.** Can a calibrated material scale resolve source travel before a falling pair meets its gate?

**Candidate and rival.** A freely recoiling mass moves m/(M+m) of the closure. Pin the source at its release mark.

**Instrument and calibration.** Read the heavy body position against a separate sparse fiducial grid with a calibrated interpolating mark separation, stationary in the initial barycentric frame; the zero-source shift is zero.

**Inputs supplied to the physical model.** The calculation supplies 3+1 weak-field spacetime with inertial coordinate t, an isolated Newtonian inverse-square force, measured masses, a marked baseline and independent clock calibration; c=40 in length units per tick. The proper-time comparison keeps the gravitational potential and kinetic terms through c⁻² and neglects radiation, self-energy and higher orders.

**Motivation from the preceding results.** B198 asks whether finite recoil is registered along with the phase port. Here the source has finite inertial mass; the geometry and gravity law are supplied independently.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 2e-07 mark units fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
