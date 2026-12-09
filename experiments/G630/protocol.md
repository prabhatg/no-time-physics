# G630 · Do emitted light-curve stretching and a marked angular size guarantee luminosity-distance reciprocity

**Question.** Do emitted light-curve stretching and a marked angular size guarantee luminosity-distance reciprocity?

**Candidate and rival.** Use the transparent geometric value D_L/[(1+z)² D_A]=1. Include loss of photons with independently known optical depth; the bolometric estimator then gives exp(depth/2).

**Instrument and calibration.** The virtual observer measures arriving bolometric flux from a standard source plus the angle of a transverse rod. Both target cases at z=.52 have identical clock stretch and rod angular size. Each issued worldline ensemble retains survival fraction and flux; these are exact weighted intensities. The quoted ratio uses a standard candle with uncorrected flux.

**Inputs supplied to the physical model.** Flat 3+1 FLRW metric with signature −+++, a present comoving observer at a=1, comoving source, Friedmann H(a) with dust and a cosmological constant, local clock law, photon propagation and c=20 mark units per tick. Redshifts are spectroscopic. Spatial surveys supply a transverse rod or a simultaneous present-day baseline. Rates, luminosity, and beam attenuation are prescribed when used. This is kinematics in a supplied metric.

**Motivation from the preceding results.** B216 found matched spectra at different projected depths and a single-annulus calibration failed. This group compares clock stretching, parallax and transverse scales with redshift fixed, and asks which optical assumptions permit a cross-instrument transfer.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 2e-08 distance-duality ratio fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
