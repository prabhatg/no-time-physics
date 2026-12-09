# T562 · Can the approaching source be detected by its own line centroid

**Question.** Can the approaching source be detected by its own line centroid?

**Candidate and rival.** Use the source share of the relative speed projected toward the observer, v_heavy/c. A supported emitter with its own astrometric origin predicts zero.

**Instrument and calibration.** The rest line and a laboratory moving stage calibrate the signed first-order Doppler discriminator. Observer lies along positive x. A known transfer calibration removes higher-order frequency terms; this observable is a simulated velocity-classical Doppler channel.

**Inputs supplied to the physical model.** The calculation supplies 3+1 weak-field spacetime with inertial coordinate t, an isolated Newtonian inverse-square force, measured masses, a marked baseline and independent clock calibration; c=40 in length units per tick. The proper-time comparison keeps the gravitational potential and kinetic terms through c⁻² and neglects radiation, self-energy and higher orders.

**Motivation from the preceding results.** B198 asks whether finite recoil is registered along with the phase port. Here the source has finite inertial mass; the geometry and gravity law are supplied independently.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 2e-08 fraction of carrier frequency fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
