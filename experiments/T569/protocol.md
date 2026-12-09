# T569 · Can expansion histories with the same instantaneous redshift predict the next pair of spectral arrivals

**Question.** Can expansion histories with the same instantaneous redshift predict the next pair of spectral arrivals?

**Candidate and rival.** Predict dz/dt_observer divided by H0 as (1+z)−H_emission/H0. Extrapolate a constant observed redshift, as in an exactly coasting expansion with fixed comoving source.

**Instrument and calibration.** Anchor the comoving source on the first received ray. Solve the two new radial null integrals on either side of that arrival, then difference the spectroscopic redshifts by the observer-clock reading. No Hubble-law velocities or analytic drift appear in the reader.

**Inputs supplied to the physical model.** Flat 3+1 FLRW metric with signature −+++, a present comoving observer at a=1, comoving source, Friedmann H(a) with dust and a cosmological constant, local clock law, photon propagation and c=20 mark units per tick. Redshifts are spectroscopic. Spatial surveys supply a transverse rod or a simultaneous present-day baseline. Rates, luminosity, and beam attenuation are prescribed when used. This is kinematics in a supplied metric.

**Motivation from the preceding results.** B216 found matched spectra at different projected depths and a single-annulus calibration failed. This group compares clock stretching, parallax and transverse scales with redshift fixed, and asks which optical assumptions permit a cross-instrument transfer.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 2e-07 redshift drift divided by H0 fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
