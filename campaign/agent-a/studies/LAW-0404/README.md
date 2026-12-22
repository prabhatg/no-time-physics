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

# LAW-0404 • Does the galaxy acceleration scale change with cosmic time?

**Underpowered. Stop before fitting.** At 5% size the held-out test would detect instantaneous Hubble tracking in about **30.1%** of simulated repetitions. Our [public lock](https://github.com/prabhatg/no-time-physics/commit/ff1cb0d09b21e3e15b68772156dbb6018ba432e1) required **90%**. This leaves the direction and magnitude of evolution unresolved. No fitted amplitudes, predictive p-value or evidence ratios. The 5.06% figure above checks the simulation under constant scale.

[Study design](freeze.md) · [Statistical analysis](power.md) · [Individual design points](galaxies.tsv) · [Six-galaxy bound](oracle.md) · [Observing proposal and controls](measurements.md) · [Proofs](Work.lean) · [Ledger](parameters.md) · [Closed lines](register.md)

![RC100 accelerations and power under calibration changes](results.svg)

## What was already known

Searched the [400-LAW index](../LAW-0400/claims.tsv), campaign calibration and predictions for RC100, Genzel, Milgrom and high-redshift rotation curves. Checked 0226–0232 for cluster and acoustic controls, [0402](../LAW-0402/next.md) for the local lock and [0403](../LAW-0403/measurements.md) plus B's [review thread](https://github.com/prabhatg/no-time-physics/pull/853) for the forecast. No earlier campaign fit of these high-z galaxies found. The 0403 derivation failed. This follow-up tests the feasibility of distinguishing two empirical laws.

1. [Genzel et al. 2017, Table 1](https://arxiv.org/pdf/1703.04310) found baryon-dominated inner disks and declining outer rotation in six massive systems. [Milgrom 2017](https://arxiv.org/abs/1703.06110) pointed out that dynamical accelerations at half light were already roughly 3–11 times the conventional local MOND scale. Modest discrepancies and declines can be compatible with MOND. He argued against large increases such as order four around z=2. His ratio uses total acceleration and a different normalization. It cannot be substituted for our baryonic ratio.
2. [Nestor Shachar et al. 2023, RC100](https://doi.org/10.3847/1538-4357/aca9cf) find median fitted dark fractions .38 and .27 in the low and high z groups. They fit disk, bulge and halo kinematics. [Puglisi et al., KURVS](https://arxiv.org/abs/2305.04382) find many flat or rising outer curves. Neither fraction nor slope alone gives the absolute, independently calibrated circular acceleration required here.
3. [Ciocan et al. 2026, MUSE-DARK III](https://arxiv.org/abs/2604.22613) report evolution for 79 star-forming systems at .33 < z < 1.44, a scale about (2.38 ± .10) × 10⁻¹⁰ m/s² around z=1, intrinsic scatter about .17 dex and fitted linear slope (1.59 ± .10) × 10⁻¹⁰ m/s² per redshift. The decompositions, selection and possible redshift-dependent systematics matter.
4. [Alcock 2026, Tables 1–2](https://doi.org/10.1093/mnras/stag1485) already confronted H tracking with **digitized** bins from that same work. With plotted errors read as 1σ, the fitted power of 1+z is .78 ± .15 statistical. Zero is disfavoured in that comparison and H tracking is within about 2.1σ, with floating normalization (1.40 ± .03) × 10⁻¹⁰ m/s². This reanalysis shares the observations. The anchor differs materially from our .863. These findings motivated a separate feasibility question. No figure was digitized here.

## What these tables can tell us

The new result is a conditional power calculation with a galaxy split, an overlapping-sample audit and a shared-calibration sensitivity, plus a six-object information bound. Published tables supply one representative effective-radius point per RC100 object. They lack the full radial likelihood. The estimated median shift in ln speed (.091) is much smaller than the median total single-galaxy uncertainty (.245). Even perfect speed measurements in the frozen design reach only 73% Gaussian power. The most valuable missing information is an independent calibration of stellar and gas mass across redshift, plus low-acceleration outer circular speeds.

**Emergence.** A fundamental metric carrying the same empirical law assigns the same probabilities to the measurements, so neither emergent time nor emergent distance receives credit.

Portfolio 15 supplied, 20 inclusive, one conditional, zero unconditional. Manuscript on hold. To replay from the study directory install [requirements](requirements.txt), put Lean and Mathlib v4.19.0 on PATH and LEAN_PATH respectively, then run **bash verify.sh**. Use **bash verify.sh --skip-lean** only for the numerical subset. The [workflow](../../../../.github/workflows/law-0404-check.yml) checks the archive against the directory before replay.
