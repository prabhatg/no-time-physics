# G632 · Does a radial BAO ruler forecast the transverse ruler in the same galaxy sample

**Question.** Does a radial BAO ruler forecast the transverse ruler in the same galaxy sample?

**Candidate and rival.** Transfer the measured D_H/r_d to D_M/r_d using F(z)=E(z) integral_0^z du/E(u) in flat fixed Ωm=0.30 ΛCDM. Use the same radial calibration with E=1+z for flat coasting.

**Instrument and calibration.** Use the DESI DR2 LRG3+ELG1 effective z=0.934 bin, the survey’s most numerous galaxy tracer. Freeze radial calibration 17.641±0.193, transverse error 0.152 and correlation −0.416. For model F, use Var(M−FR)=σM²+F²σR²−2F Cov(M,R). Both model residuals are correlated. No other bins are included.

**Inputs supplied to the physical model.** DESI reconstruction and template fits, the shared sound horizon, FLRW radial/transverse conversion and the fixed expansion histories. Taking the ratio eliminates the scalar H0 r_d/c and cannot determine the absolute distance standard. Source https://arxiv.org/html/2503.14738v3 (Table IV).

**Motivation from the preceding results.** B216 found matched spectra at different projected depths and a single-annulus calibration failed. This group compares clock stretching, parallax and transverse scales with redshift fixed, and asks which optical assumptions permit a cross-instrument transfer.

**Held-out prediction and falsifier.** The per-case values for both rules are frozen in forecast.json. Inputs identify calibration controls, independently scored held-out configurations and missed issues. Any held-out residual exceeding 1 sound-horizon units fails the deterministic comparison. For published fits the per-model bounds documented in the case and apparatus code supersede this default and express twice the propagated standard uncertainty. Retain all residuals and treat reused configurations as repeated readings of a common preparation.

**Verification.** Run `./replay.sh`. Deterministic experiments have no random seed. The instrument receives initialization data and uses its own dynamics or port readout. Published fits are retrospective consistency checks using the authors' estimates as the held-out measurement. Their values were publicly known before this registration.
