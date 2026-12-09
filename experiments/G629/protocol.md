# G629 · Can proper motion break an exact static orbital-scale degeneracy

**Question.** Can proper motion break an exact static orbital-scale degeneracy?

**Candidate and rival.** Scale disk radii, distance and GM by the same f. The single-epoch angles and spectra agree, while angular proper motion scales as 1/f. Infer equal proper motions from the matched single-epoch spectra and positions.

**Instrument and calibration.** Two astrometric frames are read across symmetric tick intervals. Each scale model shares the same lab angular/tick calibration. The denominator uses a moving projected spot; logged angles and line centers verify the matched preparation.

**Inputs supplied to the physical model.** Two circular thin annuli in 3+1 weak-field space, prescribed inverse-square law and central GM, Euclidean marks and plane-wave far-field optics. A shared laboratory tick, Doppler reference, c=20 mark units per tick and calibrated angular plate scale are inputs. Emission is prompt and persistent. The orbital normal of each annulus is known from independent imaging. These are virtual sources. The geometric method is motivated by Herrnstein et al. (1999), https://doi.org/10.1038/22972.

**Motivation from the preceding results.** B215 required spectra and astrometric angle to reconstruct distance. Warped annuli separate the locations that set velocity and acceleration. A failure of a common annulus motivates retaining the sign of the flash depth and an independent inclination.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 1e-08 ratio of angular speeds fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
