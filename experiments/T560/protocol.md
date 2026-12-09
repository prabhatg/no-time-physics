# T560 · Does recoil of the source change the first separation-gate time

**Question.** Does recoil of the source change the first separation-gate time?

**Candidate and rival.** Use the cycloidal radial fall time with GM_total. Hold the source fixed and keep its original GM; the light-test calibration is common.

**Instrument and calibration.** A detector counts inertial ticks up to the marked relative separation. The release gate sets zero; no gravitational source gives no fall from rest. The simulated counter integrates both bodies separately.

**Inputs supplied to the physical model.** The calculation supplies 3+1 weak-field spacetime with inertial coordinate t, an isolated Newtonian inverse-square force, measured masses, a marked baseline and independent clock calibration; c=40 in length units per tick. The proper-time comparison keeps the gravitational potential and kinetic terms through c⁻² and neglects radiation, self-energy and higher orders.

**Motivation from the preceding results.** B198 asks whether finite recoil is registered along with the phase port. Here the source has finite inertial mass; the geometry and gravity law are supplied independently.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 1e-06 ticks fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
