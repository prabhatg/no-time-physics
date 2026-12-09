# G624 · Can an external force balance break the G–mass ambiguity left by fall clocks

**Question.** Can an external force balance break the G–mass ambiguity left by fall clocks?

**Candidate and rival.** Keep all orbital gate readings identical by multiplying both masses by f and dividing G by f; the weighed payload becomes f times its original mass. Equal orbital records imply the original payload mass.

**Instrument and calibration.** The payload is independently subjected to force 0.27 calibrated force units. The inertial accelerometer is referenced to a laboratory mass, mark and clock. The navigation subsystem only reads GM_total. The disconnected gate withholds the weighing trigger.

**Inputs supplied to the physical model.** The calculation supplies 3+1 weak-field spacetime with inertial coordinate t, an isolated Newtonian inverse-square force, measured masses, a marked baseline and independent clock calibration; c=40 in length units per tick. The proper-time comparison keeps the gravitational potential and kinetic terms through c⁻² and neglects radiation, self-energy and higher orders.

**Motivation from the preceding results.** B198 asks whether finite recoil is registered along with the phase port. Here the source has finite inertial mass; the geometry and gravity law are supplied independently.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 2e-10 mass units fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
