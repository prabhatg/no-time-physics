# G628 · Can a warped two-annulus survey predict the geometric distance from spectra and angular gradients

**Question.** Can a warped two-annulus survey predict the geometric distance from spectra and angular gradients?

**Candidate and rival.** Infer the systemic angular radius from tangent rotation constant, measured angular velocity gradient and the ratio of annular sines. Use signed depth/acceleration and the independently imaged tilts. Reduce the same measurements as a front-side, exactly edge-on disk.

**Instrument and calibration.** Read independent astrometric angle, systemic line acceleration magnitude, gradient and tangent velocity. The target distance is fixed by the virtual external baseline; zero-source spectra give no rotation curve. Compare reconstructed distance to the fixed target and preserve the naive reduction.

**Inputs supplied to the physical model.** Two circular thin annuli in 3+1 weak-field space, prescribed inverse-square law and central GM, Euclidean marks and plane-wave far-field optics. A shared laboratory tick, Doppler reference, c=20 mark units per tick and calibrated angular plate scale are inputs. Emission is prompt and persistent. The orbital normal of each annulus is known from independent imaging. These are virtual sources. The geometric method is motivated by Herrnstein et al. (1999), https://doi.org/10.1038/22972.

**Motivation from the preceding results.** B215 required spectra and astrometric angle to reconstruct distance. Warped annuli separate the locations that set velocity and acceleration. A failure of a common annulus motivates retaining the sign of the flash depth and an independent inclination.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 2e-06 length units fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
