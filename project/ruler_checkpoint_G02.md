# Do bound quantum rulers supply the spatial response missing from G01?

**G02 • 6 December 2026 (Eastern).** A scalar weighting every local term of a bound quantum device by the same factor changes its transition frequencies and leaves its equilibrium size fixed. Both devices passed the weak clock test in all nine mass–radius pairs. Both failed the spatial test in all nine. Changing the microscopic length law can preserve the entire local energy spectrum while reversing the ruler response. This is an identifiability result within a specified family of models.

## Model and observables

G01 passed enclosed source mass between spherical shells of assigned area and integrated the flux per area to obtain the exterior rate A=exp(−M/r) in geometrized units. G02 takes that static field as input. In each small patch an s-wave bound pair has two candidate internal interactions, attractive Coulomb and harmonic confinement. These model electromagnetic and elastic binding phenomenologically. A local nearest-neighbor hopping Hamiltonian and an onsite potential determine the first excitation gap and the RMS ground-state separation. Each specimen can be calibrated against its own zero-mass values. We compare equilibrium specimens at different locations in the point-device limit. The ratio of atomic length to the gravitational gradient scale is assumed negligible. Actual transport, clock preparation, tidal distortion and an energy source for the support are unmodeled.

In the primary hypothesis every local term is multiplied by A. Thus H(A)=A H(1). Eigenvectors are invariant, and energy gaps all scale as A. Two supported-clock ratios therefore equal A(out)/A(in), as in G01. Since its optical propagation and center-of-mass action are held fixed, this change in modeling the device does not alter G01's leading radial tidal response or half-strength bending. No new trajectory claim follows. The underlying grid, asymptotic time normalization, bare mass, binding strengths, ℏ and the source-to-field coupling supply interval and energy scales. Event precedence alone fixes none of these.

## A stronger counterexample

Let s=A^q and U_s u(x)=u(x/s)/sqrt(s) for the reduced radial wavefunction. In the continuum H_q=A U_s H_0 U_s† has kinetic coefficient A s² and potential A V(x/s). Every gap scales by A at every q, but every RMS radius scales by s. This exact identity holds for each potential on the positive half-line. In a fixed box with a fixed mesh it need only hold approximately. In a slowly varying isotropic coordinate grid, the number of calibrated rods across a unit coordinate length scales by 1/s. Thus the inferred spatial coefficient is gamma=log(s)/log(A) to leading order, when compared with the weak isotropic GR spatial line element (1+M/r)|dx|. The sphere-area prescription from G01 is used only to import the leading scalar field here. A higher-order coordinate identification would need its own test.

| Frozen microscopic rule | Fitted parameters | Clock passes /18 | Ruler passes /18 | Leading ray coefficient with inherited optics | Leading ray coefficient if local light speed in rod/clock units is imposed |
|---|---:|---:|---:|---:|---:|
| Uniform generator weighting, q=0 | 0 | 18 | 0 | 2 | 2 |
| Contracting bound length, q=+1 | 0 | 18 | 18 | 2 | approximately 4 |
| Expanding bound length, q=−1 | 0 | 18 | 0 | 2 | approximately 0 |

The 18 tests per row are two devices × three masses × three radii. Mass and radius set the local physics only through their ratio here. Counts measure deterministic parameter coverage. The mixed-species control combines the q=0 Coulomb rows with the q=1 spring rows. All 18 clock checks pass and only the nine spring checks pass for spatial response. Universal coupling would require additional physics.

## Light as an independent probe

In a fixed grid the inherited leading optical index is n=1/A. Alternatively, requiring unit light speed when measured by each local rod and clock gives n=(L_flat/L)/A. That requirement is an extra interaction postulate. For n=exp[(1+q)M/r], the inward transverse gradient of log(n) integrated along a straight incoming path of impact parameter b gives deflection 2(1+q)M/b. Numerical quadrature checked the leading integral for both impact parameters at every held-out mass and device setting. The independent GR benchmark is 4M/b for endpoints at infinity, or PPN coefficient 2(1+gamma) with GR gamma=1. See C. M. Will, Living Reviews in Relativity 17, 4, §4.1.1, https://doi.org/10.12942/lrr-2014-4 . This first-order calculation does not resolve higher-order ray trajectories. Merely shrinking a material ruler cannot change an asymptotically measured photon direction when the photon propagation rule is held fixed.

## Numerical evidence, failures and reproduction

At spacing .025 and outer boundary 32 the primary inferred gamma lay between −1.33e−10 and 4.57e−10. Its largest clock error relative to the small shift A−1 was 9.63e−10. For q=+1 the inferred gamma ranged from 0.999791 to 1.000131. Across both alternative laws the largest fine-grid fractional clock-shift error was 0.000392. Repeating at outer boundary 40 gave the same classifications. Coarser meshes and all signed predictions are archived. No gravity observable was used for calibration. The +1 control was deliberately constructed to exhibit the target response and has no evidential weight as a derivation of GR. There is no laboratory dataset.

Run from the unzipped directory with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Check the archived manifest first. Run predict.py to generate predictions.csv (216 spectra ratios, each based on the two lowest levels) and score.py to generate scores.csv and rays.csv. The scorer verifies the pre-score byte commitment. For cross-platform reruns compare the prediction numbers with the archived file before regenerating committed.sha256 in a separate copy. protocol.md and freeze.sha256 record the pre-run comparison. No random numbers are used.

**Next discriminating experiment.** Introduce a propagating interaction field with a local transport rule fixed independently of the clock, let the same link exchanges set both the static binding potential and transverse wave travel, then measure their responses separately. Include a change in source distribution at fixed mass and a species-dependent coupling control. A test confined to assigning q or identifying a rod calibration with a photon law cannot decide this question. Dynamical sourcing, metric universality, spin-2 propagation and the 3+1 Einstein equations remain open.
