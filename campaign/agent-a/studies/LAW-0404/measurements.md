# Where the next measurement has leverage

## Observing budget

Let $x=\sqrt{y/k}$. At fixed baryonic acceleration the logarithmic speed response to the scale is $x/[4(\exp x-1)]$, between zero and 1/4 by convexity of exp. Thus $\Delta\ell\le\ln E/4$. The mass response is $T=1/2-x/[4(\exp x-1)]$ and the radius response at fixed masses is $1/2-2T$. These derivatives explain why massive central disks can be poor probes even at high z.

[Design grid and KURVS rows](budget.log) · [Reproduce](budget.py). Here the total error refers to the mean log circular speed relative to an independently known local anchor. The last column assumes independent error .12 per **held-out galaxy** and a shared .04 floor. Numbers assume similar galaxies and an externally calibrated reference, with no information lost to additional fitting. Include any local-anchor error in the shared budget. Recompute the split statistic once a candidate table exists.

|z|y|Expected H/C speed excess|Maximum total log SD at 90%|Minimum test galaxies|
|---:|---:|---:|---:|---:|
|1|.1|13.49%|.03904|Unreachable at that floor|
|2|.1|27.76%|.07558|4|
|2|1|20.28%|.05697|9|
|2|3|14.28%|.04119|150|
|3|.1|40.38%|.10464|2|

For shared f and independent s use $f^2+s^2/N \le (\Delta\ell/3.24152)^2$. At z=2 and y=.1, a shared .08 defeats any N, while .20 independent with .04 shared needs ten held-out objects. The 7.56% benchmark is a log SD for that specific contrast. It cannot be assigned to an instrument from spectral resolution. In a disk with 80% gas, independent .20 dex per mass, .05 log-radius and .04 log-speed measurement errors give first-order total .116 under C. At .10 dex each the estimate falls to .068. Shared biases, outer pressure gradients, conversion factors and correlated line selection must fit within the remaining margin.

## A second survey as an aperture check

[Puglisi et al. 2023, MNRAS 524, 2814](https://academic.oup.com/mnras/article/524/2/2814/7221661), [Tables 1–2](https://arxiv.org/pdf/2305.04382), supply 22 individual KURVS-CDFS rotation-curve summaries. [Transcription](kurvs.tsv) includes stellar mass, optical size, Hα maximum radius, dispersion, rotational support and **error only** on the outer velocity ratio. No central slope is needed. Some of their slopes use extrapolation to seeing-adjusted radii. Neither the slope error nor rotational support is the uncertainty of an absolute pressure-corrected speed.

Apply their thin-disk mass prescription with molecular fraction .40, so $M=M_* / .60$, using $R_d=R_e/1.68$ at the optical Re and at each actual Hα extent, without extending a curve. Median central y changes from 2.244 to .335. At the outer extent 18/22 have y < 1 and 3/22 have y < .1. Just 10/22 extend to six intrinsic disk scales. In an exploratory quality sensitivity requiring printed support ≥1.5 and dropping merger flag 10 and asymmetric 21, 8/9 and 2/9 are below 1 and .1 respectively. These are mass-model estimates, not circular speeds or additional test points. At large radius, a low photometric y can coexist with severe pressure support. No survey pooling.

**Availability.** The Genzel and RC100 papers provide curves graphically. Their tabulated values are summaries. The KROSS [catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/503/1753) lists an outer speed summary, [Lang's deposit](https://zenodo.org/records/2595144) a talk, and the [MUSE-DARK release page](https://dark.univ-lyon1.fr/data-releases/) could not be retrieved during this audit. No public individual radial array with the needed matched mass and kinematic uncertainties was obtained. We used no figure coordinates, re-extracted cubes or stacked values as individual speeds. Request tables of angular radii, line-of-sight velocities, inclination, PSF and spectral response, pressure tracers, mass profiles and joint draws or an instrument likelihood, including non-detections. A single representative radius loses information about the shape.

## Instrument priorities

1. **JWST plus ALMA.** Prioritize extended low-mass gas-rich disks near z=2–3 with resolved outer rotation, enough inclination to recover speeds, and independent mass constraints. [MSA-3D](https://doi.org/10.3847/1538-4357/ada617) is a z≈1 precedent. [NIRSpec IFU](https://jwst-docs.stsci.edu/jwst-near-infrared-spectrograph/nirspec-observing-modes/nirspec-ifu-spectroscopy) can map nebular emission, while [ALMA-ALPAKA](https://arxiv.org/abs/2303.16227) demonstrates CO and neutral carbon kinematics. Match cold and ionized gas apertures. CO faintness and uncertain conversion in metal-poor disks can erase the benefit. Use independent dust and line constraints on mass.
2. **[VLT/ERIS SPIFFIER](https://www.eso.org/sci/facilities/paranal/instruments/eris/doc/ERIS_User_Manual_v113.0.pdf).** Use spatially resolved near-IR spectra for beam and pressure gradients where lines are accessible. Validate recovery with injected disks, including clumps and inclination errors. A bright high-y centre alone has little leverage.
3. **[ELT/HARMONI](https://elt.eso.org/instrument/HARMONI/).** Target faint outer fields at matched resolution with independent inclination and mass information. Smaller spatial elements can resolve streaming and dispersion. They cannot remove a common mass offset.

None has demonstrated a 7.56% **total** budget here. Before reopening, require matched controls at low z, report redshift-dependent mass and tracer zero points, then propagate them through the frozen split. A gas-rich galaxy with no coherent rotation fails the design even if its estimated acceleration is tiny.
