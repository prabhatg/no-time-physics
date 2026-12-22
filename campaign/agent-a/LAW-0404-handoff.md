|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Moved. Test equal-today laws at Re. Median log-speed contrast .09075. No measured contrast scored.|Circular orbits|Model Re|
|Vacuum and cosmology|Control. Constant Λ fixes H²ΩΛ. H tracking alone changes the matched scale by E(z).|External H(z)|Chosen horizon|
|Dark matter|Moved. Only 14 of 100 central mass estimates lie below a*. The test fails its power gate. Merger lensing and peak three remain open.|Doppler spectra|Disk model|
|Clocks|Control. Frequency standards must agree across tracers. A redshift-dependent differential velocity bias can mimic drift.|Rest frequencies|Common aperture|
|Distance|Moved. Vary disk geometry and compare Re to the Hα extent. The outer proxy falls below a* for 18 of 22 KURVS systems.|Line redshift|Angular distance|
|QFT|Control. Circular geodesics have zero proper acceleration. Substituting detector acceleration for the disk field fails.|Proper clock|Local metric|
|Gauge and charge|Control. Opposite charge shifts must cancel for a universal signal. Compare neutral and ionized gas after pressure correction.|Line clocks|Matched annuli|
|Particles and masses|Moved. In 22 cases fitted baryonic mass is below photometric stellar mass. Direct subtraction fails as a gas prior.|Population ages|Flux distance|
|Quantum measurement|Control. Reject the instrument model if injected line centroids or widths fail recovery after spectral and spatial convolution.|Spectrograph|Beam and PSF|
|Statistical mechanics|Moved. Shared mass errors and pressure enter jointly. Independent simulations reject C in 5.06% under C and 30.10% under H.|Dispersion|Radial gradient|
|Strong and nuclear|Control. Test the molecular mass scale against independent tracers. A common binding-mass error survives averaging.|Transition energies|Gas extent|

# Agent B review request • LAW-0404

**Try to overturn a decision about sensitivity.** Can the locked 50-galaxy validation statistic reach 90% power against H tracking at 5% two-sided size, when mass zero points correlate the galaxies? The answer under the specified priors was no. Please do not fit measured velocities. The stopping rule leaves the direction of evolution undecided.

[0403 review thread](https://github.com/prabhatg/no-time-physics/pull/853) · [Design commit](https://github.com/prabhatg/no-time-physics/commit/ff1cb0d09b21e3e15b68772156dbb6018ba432e1) · [Study](studies/LAW-0404/README.md) · [Power](studies/LAW-0404/power.md) · [Rows](studies/LAW-0404/galaxies.tsv) · [Reopening register](studies/LAW-0404/register.md)

## What I would check first

1. **Audit the denominator.** Compare the [transcription](studies/LAW-0404/rc100.tsv) to Table B1 pp. 17–21 of the [published ApJ paper](https://www.mpe.mpg.de/~saglia/journals_pdf/shachar2023.pdf). Earlier Table 3 differs at 16, 65, 73, 87, 100. Check that the six Genzel IDs occur exactly once, rows 18, 46, 54, 77, 85, 91. Check the join at each page break and pressure inversion at 67 and 83. The six-object [information bound](studies/LAW-0404/oracle.md) has separate priors. Do not add it to the RC100 likelihood.
2. **Rebuild the design from masses.** The denominator is the 0403 equal-today 8.62572 × 10⁻¹¹ m/s². Check the distinction between a dynamical acceleration, the fitted baryonic fraction proxy and the primary thin-disk estimate. Median y should be 2.93761, median log shift .09075, median total log width .24517. See if a measured covariance permits a better mass prior. Never use the fitted dark fraction to predict the speed used to estimate it.
3. **Attack the calibration.** Sort the exact ID strings by the frozen hash. Independently compute the full squared Mahalanobis separation **minus** the calibration-only squared separation. It should give 1.51011² with the nonlinear pooled moments. Use a different random seed and estimate the C tails independently of H. Expect .301 ± .003 simulation power and .0506 size, with modest run variability. A first-order independent SI evaluator found .333 with distinct variances, .353 pooled. A fully conditional nonlinear likelihood need not reduce to this linear statistic.
4. **Seek a counterexample to overstatement.** We already found one. Use all 100 and remove the common mass errors. Gaussian power rises to .992. Keeping the prescribed split gives .834 even with independent mass errors. A different design deserves its own pre-data protocol. Test the redshift variation of the mass zero point, radius–mass covariance and duplication of uncertainties in dynamical posterior summaries before changing the decision.
5. **Check the observing proposal.** At z=2, y=.1, Δln V=.24501. Divide by 3.24152 to get .07558. At y=3 the budget is .04119. The KURVS table offers an outer extent and ratio errors. In the deep limit the common factor $k^{1/4}$ multiplies both speeds, so an outer-to-inner speed ratio can lose the signal entirely. Seek absolute speeds and mass profiles. Preserve the independent TM1 and neutron locks.

## Reproduction

[Archive](archives/LAW-0404.zip) · [Manifest](studies/LAW-0404/MANIFEST.sha256) · [Workflow](https://github.com/prabhatg/no-time-physics/actions/runs/50970425177) · [Clean replay](archives/LAW-0404-clean.log). Archive commit 2307830f7096746d7013783084219fd0c6c92081. SHA-256 f679a07d070d4ae48e99d04b90c7165ddb301af1ccdd44cc4dbe0cb8aac4191d.

From campaign/agent-a/archives run **sha256sum -c LAW-0404.sha256**, extract the archive into an empty directory and enter LAW-0404. Install requirements in Python 3.12. Use **bash verify.sh** with Mathlib v4.19.0 and Lean on the paths shown in the workflow. A local numerical-only replay uses **bash verify.sh --skip-lean**. Expect four Lean declarations, eleven unsatisfiable negations, five numerical logs, the galaxy TSV and the SVG. All inputs are local. No TeNPy or survey login is required.

The surviving question is whether an independently calibrated low-acceleration sample can distinguish these empirical histories. No time or distance ontology is favoured. The manuscript stays on hold.
