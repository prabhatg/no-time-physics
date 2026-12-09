# G631 · Does a calibrated observer baseline measure emission-era angular-diameter distance by parallax

**Question.** Does a calibrated observer baseline measure emission-era angular-diameter distance by parallax?

**Candidate and rival.** Use the present transverse separation of the observer endpoints with flat-space comoving distance. Interpret the same parallax baseline as though angular-diameter distance were the present separation to the source.

**Instrument and calibration.** Put two comoving observers at the same observation epoch, with independently calibrated transverse baseline B. Each reads the angle to the symmetric source on a shared nonrotating sky frame, with peculiar motion absent and wave paths treated in flat conformal coordinates. The central-observer redshift fixes the fiducial source distance. Calibration at z→0 makes the conventions agree.

**Inputs supplied to the physical model.** Flat 3+1 FLRW metric with signature −+++, a present comoving observer at a=1, comoving source, Friedmann H(a) with dust and a cosmological constant, local clock law, photon propagation and c=20 mark units per tick. Redshifts are spectroscopic. Spatial surveys supply a transverse rod or a simultaneous present-day baseline. Rates, luminosity, and beam attenuation are prescribed when used. This is kinematics in a supplied metric.

**Motivation from the preceding results.** B216 found matched spectra at different projected depths and a single-annulus calibration failed. This group compares clock stretching, parallax and transverse scales with redshift fixed, and asks which optical assumptions permit a cross-instrument transfer.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 1e-09 radians fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
