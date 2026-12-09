# G626 · Can two separated proof masses resolve the radial tide around the emitter

**Question.** Can two separated proof masses resolve the radial tide around the emitter?

**Candidate and rival.** Take the signed finite difference of the local radial accelerations at two positions separated by L. A freely falling uniform-field approximation predicts zero differential mark acceleration.

**Instrument and calibration.** Independently etched marks calibrate the initial gap. Release two proof masses from rest relative to the apparatus, read the early change in gap at two durations and Richardson-extrapolate. Both use the same central mass and the zero-gravity gap is constant.

**Inputs supplied to the physical model.** 3+1 weak-field Kepler geometry, a Euclidean length standard and an external inertial time are supplied. Binary masses, G, speed c, inclination, line of nodes and far-field small-angle optics are known inputs. Post-Newtonian clock corrections are integrated along Newtonian trajectories.

**Motivation from the preceding results.** B214 resolved both source motion and the falling clocks’ velocity term. Moving to an eccentric bound orbit tests the periodic piece after an independent mean-rate fit and permits a comparison with observed spectra and angular positions.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 1e-07 mark units per tick squared fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
